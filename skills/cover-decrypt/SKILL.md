---
name: cover-decrypt
description: TVBox Python Spider 封面解密技能——封面 magic bytes 真图校验、加密封面解密（AES/XOR/伪装后缀）、localImg 回源、封面代理改写。仅当用户以命令「/封面解密」触发时使用；普通写/修爬虫只做常规封面校验，不自动启用解密。
---

# 封面解密技能（命令触发）

## 触发铁律

调用命令：`/封面解密 <蜘蛛文件或封面URL> [问题描述]`。

- **只有用户明确发出 `/封面解密` 命令才启用本技能**；未触发时只做常规封面校验（绝对 URL、真图 magic bytes），不引入解密逻辑。
- 先取证再解密：抓封面原始字节看 magic 与结构，判定是真图、伪装后缀、加密字节还是防盗链拦截，不凭状态码下结论。

## 1. 真图校验：看 magic bytes，不看状态码

HTTP 200 不等于封面是真图。加密字节、HTML 挑战页、JSON 错误体都可能 200，壳里表现为封面空白。

| 格式 | magic bytes（文件头） |
|---|---|
| JPEG | `FF D8 FF` |
| PNG | `89 50 4E 47` |
| GIF | `47 49 46 38` |
| WebP | `52 49 46 46` + 偏移 8 处 `57 45 42 50` |
| AVIF/HEIC | 偏移 4 处 `66 74 79 70`（ftyp） |

- 校验方法：请求封面取前 16 字节比对 magic；测试器 cover 阶段同口径自动校验。
- magic 不符先分型：HTML/JSON = 被拦或防盗链；固定头 + 乱码 = 加密；后缀与 magic 不符 = 伪装后缀（内容是真图则壳多半能播，纠正 Content-Type 即可）。

## 2. 加密封面解密

常见形态与处理：

- **XOR 异或**：字节与固定 key 循环异或。已知明文攻击：JPEG 头 `FF D8 FF` 与密文前 3 字节异或得 key 前缀，结合站内 JS 还原完整 key 与周期。
- **AES（ECB/CBC）**：key/iv 藏在站内 JS 或接口响应里；壳内 pycryptodome 可用，`from Crypto.Cipher import AES` 须 try 兜底。解密后校验 magic，填充异常时试截断到 16 字节倍数。
- **头尾拼接/偏移**：真图前加固定字节头、或字节序翻转。定位 magic 出现偏移，切掉伪装头后即真图。
- **Base64/文本包装**：响应是文本而非字节时先解码再验 magic。
- 解密逻辑放 localProxy 回源里执行（见第 3 节），不把解密后图片落盘缓存成静态文件；key 从站点现行 JS/接口动态取，不硬编码易失效的旧 key，取不到时用内置兜底并注明。

## 3. localImg 回源

封面需解密、防盗链或纠正 Content-Type 时，`vod_pic` 不直给上游 URL，改走壳本地代理：

- `vod_pic` = 壳代理地址（`getProxyUrl()` + 业务参数，如 `do=py&img=<编码后的上游URL>`）；多仓壳无 `getProxyUrl` 时 `hasattr` 兜底本机服务或直链。
- `localProxy(param)` 拉上游（带 Referer/UA/Cookie 过防盗链）→ 解密/切头 → 按真格式返回字节与 Content-Type（`image/jpeg`/`image/png`/`image/webp`）。
- 回源失败返回占位图或 404 快速失败，不挂死列表渲染；单图 timeout ≤8 秒。
- 列表批量封面注意并发：壳逐图请求，代理内不做串行重试叠加。

## 4. 封面代理改写

- 上游封面域名被拦/防盗链时，封面 URL 改写走代理兜底（代理技能 `/代理` 触发后配合）；改写后仍须验 magic，代理返回挑战页不算通。
- 相对路径封面一律补全为绝对 URL 再交付，壳不解析相对 `vod_pic`。
- 封面与播放同源拦截时，封面、清单、分片用同一套 UA/Referer 策略，避免封面通播放不通或反之。

## 验收

- 抽样封面 magic bytes 真图校验通过，测试器 cover 阶段 ok。
- 壳模拟 localImg 回源返回真图字节与正确 Content-Type。
- 真机列表封面显示正常后才算交付完成；解密 key 来源与失效兜底写进验证表。
