# 灵风影视爬虫闭环技能包 LFBIBI-PY

爬虫编写 → 测试验收 → 交付上架，一条闭环。面向 TVBox / 影视仓 / OK影视 / 猫影视 / FongMi 系 Python Spider。

## 闭环

```
写/修爬虫 (skills/movie-spider) → 12阶段实测 (skills/spider-tester) → 交付 (双回传/配置同步/全量回归)
        ↑                                                              |
        └──────────── 真机报坏 / 测试真故障，第一时间回修 ────────────┘
```

1. **爬虫**：从站点 URL 侦查分类树全量提取，骨架生成单个零注释、多壳兼容交付 py（六层兜底、品牌水印冻结）。
2. **测试**：测试器 Ultimate 12 阶段全链实测，双壳精确模拟（酷鱼影视 5.0.0 + 多仓版，Chaquopy Python 3.8、无 curl_cffi），自动区分环境拦与真故障。
3. **交付**：原文件名双回传覆盖并核验 sha256，TVBox 配置同步增删，串行全量回归，真机壳内起播/拖进度确认。

## 快速开始

```bash
pip install -r requirements.txt
# 测试一个蜘蛛
python skills/spider-tester/scripts/test_runner.py 示例蜘蛛.py skills/spider-tester/examples/示例蜘蛛.py
# 代理辅助复测（防代理改写链接类故障漏检）
SPIDER_PROXY_PREFIX=https://your-proxy.example/ python skills/spider-tester/scripts/test_runner.py <文件.py> <路径>
```

写新爬虫：读 `skills/movie-spider/SKILL.md`，从 `skills/movie-spider/assets/spider_skeleton.py` 复制骨架填充。

## 目录

- `SKILL.md` 闭环主入口（AI Agent 触发与流程）
- `skills/movie-spider/` 影视爬虫技能：SKILL.md、references/（API 契约/壳兼容/站点侦查/品牌水印/交付规则）、assets/（骨架与效果图）、scripts/（自测模板）
- `skills/spider-tester/` 测试器技能：SKILL.md、SHELL_COMPAT.md 双壳规范、scripts/test_runner.py、examples/、tests/

## 判定口径

正常只给全链实测通过（category/detail/play/playcheck 全 ok）；有分类数据空无网络证据 = 真故障；home 全空级联失败 = 环境拦（真机可能正常，不硬判失效）；仅 playcheck 未过 = 待定性。不凑 PASS。

## 在另一个 Muse 里使用

把本仓库克隆到 Muse 的自定义技能目录，技能会自动被发现：

```bash
git clone https://github.com/lfbibi/LFBIBI-PY.git ~/workspace/custom-skills/lfbibi-py
pip install -r ~/workspace/custom-skills/lfbibi-py/requirements.txt
```

然后直接对 Muse 说：

- 「用影视爬虫技能写这个站：<站点URL>，测试器验收后交付」
- 「按影视爬虫技能修复这个 py，测试器同步兼容优化」
- 「用测试器测一下这个蜘蛛能不能用」

Muse 会读 `SKILL.md` 主入口，走爬虫编写 → 12 阶段测试验收 → 交付闭环。

单独手动测一个蜘蛛：

```bash
python3 ~/workspace/custom-skills/lfbibi-py/skills/spider-tester/scripts/test_runner.py <蜘蛛.py> <蜘蛛.py路径>
# 看 12 阶段结果、健康分与根因建议；代理辅助复测：
SPIDER_PROXY_PREFIX=https://your-proxy.example/ python3 ~/workspace/custom-skills/lfbibi-py/skills/spider-tester/scripts/test_runner.py <蜘蛛.py> <蜘蛛.py路径>
```

更新技能：

```bash
cd ~/workspace/custom-skills/lfbibi-py && git pull
```
