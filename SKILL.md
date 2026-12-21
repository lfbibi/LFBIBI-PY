---
name: lingfeng-spider-suite
description: 灵风影视爬虫闭环技能包——爬虫编写（movie-spider）→ 测试（spider-tester Ultimate 12 阶段）→ 交付（双回传/配置同步/全量回归）。用户要求写影视爬虫、修复 TVBox py 爬虫、测试验证蜘蛛能不能用、壳里没数据排查、交付上架时使用。TVBox / 影视仓 / OK影视 / 猫影视 / FongMi 多壳兼容。
---

# 灵风影视爬虫闭环技能包

爬虫 → 测试 → 交付，一条闭环。两个子技能：

| 子技能 | 路径 | 职责 |
|---|---|---|
| 影视爬虫 | `skills/movie-spider/SKILL.md` | 从站点 URL 写出单个零注释、多壳兼容的交付 py |
| 爬虫测试器 | `skills/spider-tester/SKILL.md` | 12 阶段全链实测、双壳精确模拟、环境拦与真故障区分 |

## 闭环流程

### 1. 爬虫编写 / 修复（movie-spider）
按 `skills/movie-spider/SKILL.md` 标准任务流：侦查站点与分类树全量提取 → 骨架生成（六层多壳兜底、品牌水印冻结、零注释）→ 独立自测 5 主 API。修复已有蜘蛛同样走此标准：先复现、查官网换可用地址（核对站点特征防仿冒）、壳兼容层重做，不靠猜。
- 壳规范：`skills/spider-tester/SHELL_COMPAT.md`（酷鱼 5.0.0 + 多仓版，Chaquopy Python 3.8、无 curl_cffi）
- 参考：`skills/movie-spider/references/`（api-contract / shell-compat / site-recon / brand-watermark / delivery-rules）

### 2. 测试验收（spider-tester）
```bash
pip install -r requirements.txt
python skills/spider-tester/scripts/test_runner.py <蜘蛛文件名.py> [蜘蛛文件路径]
# 代理辅助复测（防代理改写链接类故障漏检）：
SPIDER_PROXY_PREFIX=https://your-proxy.example/ python skills/spider-tester/scripts/test_runner.py <文件.py> <路径>
```
12 阶段：load / shellcompat / init / home / homeVideo / category / page2 / detail / play / playcheck / search / cover。
判定口径：
- 正常只给全链实测通过：category/detail/play/playcheck 全 ok，核心 warn 不判正常
- 有分类但数据空 + 无拦截证据 = 真故障，回到第 1 步修复，修完重测
- home 全空 + 级联失败 = 环境拦（出口被拦，真机可能正常），不硬判失效、不删
- 判正常的文件加代理模式复测一遍，防代理改写链接类漏检

### 3. 交付
- 交付单个零注释 `.py`（原文件名一字不改）+ 独立自测脚本 + 验证表（逐 API PASS/FAIL、根因与修复）
- 双回传：修复版同步到分发位置与源位置（同名直接覆盖），拉回核验 sha256 一致
- 配置同步：新增/删除/失效的 py 同步更新 TVBox 配置条目（按纯净/全量分类进对应配置，失效删条目，待观察未确认不删）
- 全量回归：每次交付或修复后串行跑全部已交付蜘蛛自测，失败区分已知挂 / 环境出网拦 / 待定性 / 真失败
- 真机确认：测试器过 ≠ 壳里一定能播，最终以真机壳内起播/拖进度为准；真机报坏第一时间回第 1 步修

## 铁律
- 交付文件零注释、测试代码外置、品牌水印冻结项原样保留
- 分类全量：一级分类只进导航，子分类与筛选维度全量进筛选器，不删减不自造
- 纯直连优先，代理仅作辅助测试/兜底，交付不强制代理
- 不凑 PASS：测不通写证据分级（真故障/环境拦/待定性），不硬判、不假报
