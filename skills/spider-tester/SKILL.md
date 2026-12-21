---
name: lingfeng-spider-tester
description: 灵风PY爬虫测试器 Ultimate——TVBox/影视仓/FongMi 系 Python Spider 12 阶段全链实测。用户要求测试、验证、修复影视爬虫 py 文件、判断蜘蛛能不能用、壳里没数据排查时使用。双壳精确模拟（Chaquopy Python 3.8）、环境拦与真故障自动区分、播放深检。
---

# 灵风PY爬虫测试器 Ultimate

## 触发
- 测试/验证某个 TVBox Python 爬虫（Spider）能不能用
- 修复蜘蛛前复现、修复后验收
- 壳里只有分类没数据、加载无数据、不能播放等真机故障排查

## 用法
```bash
pip install -r requirements.txt
python skills/spider-tester/scripts/test_runner.py <蜘蛛文件名.py> [蜘蛛文件路径]
# 结果增量落盘 skills/spider-tester/scripts/.test_results/<md5>.json，stdout 输出 ASCII 摘要
# 代理辅助复测（防代理改写链接类故障漏检）：
SPIDER_PROXY_PREFIX=https://your-proxy.example/ python skills/spider-tester/scripts/test_runner.py <文件.py> <路径>
# 配置 ext 原值注入：
SPIDER_EXT='<ext原值>' python skills/spider-tester/scripts/test_runner.py <文件.py> <路径>
```

## 12 阶段
load / shellcompat / init / home / homeVideo / category / page2 / detail / play / playcheck / search / cover
每阶段 ok/warn/skip/fail/timeout + 证据 + 耗时；汇总 health_score 健康分 + diagnosis 根因建议。

## 双壳兼容（详见 SHELL_COMPAT.md）
- 酷鱼影视 5.0.0（FongMi 系）+ 酷鱼影视多仓版（catvod 系），均 Chaquopy Python 3.8、无 curl_cffi
- shellcompat 静态审计：3.8 语法、核心方法重写、签名必填参数、getProxyUrl/regStr 依赖警告、超时叠加启发式
- curl_cffi 硬依赖拦截：壳内 ImportError 整站无数据，硬依赖判真故障，try 兜底放行
- 返回严格校验：JSON 可序列化、vod_id 字符串、字段缺失、vod_pic 绝对 URL、pagecount 数字、vod_play_url 的 $ 格式、parse/header 类型

## 判定口径
- 正常只给全链实测通过：category/detail/play/playcheck 必须全 ok，核心 warn 不判正常
- 有分类但分类/搜索数据空 + 无网络拦截证据 = 真故障（站点改版/代理改写链接解析失效）
- home 全空 + 级联失败 = 环境拦（出口被重置/拦截，真机可能正常，不硬判失效）
- 仅 playcheck 未过 = 待定性；shellcompat fail = 真故障
- 播放深检：m3u8 下钻分片真字节、okhttp UA 重试、parse=1 网页降 warn、封面 magic bytes、localProxy 回源校验
- 防盗链警告片判 fail（实证）：清单含 `__vnotice` 警告标记、或分片大量重复循环（段数异常多且唯一率极低）→ playcheck 直接 fail。警告片分片是真 TS 字节、HTTP 200，只验字节会假 PASS；根因多为签名过期后去签名，修法是现取新鲜签名（见 movie-spider references/site-recon.md 防盗链节）
- quick 扫描不覆盖判定（实证教训）：quick 只查语法/静态项，**不得覆盖全链判定、分类与修复队列**；无自测/未实测不判正常。曾有每小时 quick 把判定刷成全正常、待观察清零，靠好快照才恢复——quick 结果只能作增量提示，全链判定以 12 阶段实测为准

## 注意
- 单直连测试不够：判正常的文件定期加代理模式复测，防代理改写链接类故障
- 测试器过 ≠ 壳里一定能播，最终以真机壳内起播/拖进度为准
