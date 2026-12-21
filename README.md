# 灵风PY爬虫测试器 Ultimate

TVBox / 影视仓 / FongMi 系 Python Spider 的 12 阶段全链实测工具，按真实 APP 壳（酷鱼影视 5.0.0 + 多仓版，Chaquopy Python 3.8）精确模拟，自动区分环境拦与真故障。

## 快速开始
```bash
pip install -r requirements.txt
python scripts/test_runner.py 示例蜘蛛.py examples/示例蜘蛛.py
cat scripts/.test_results/*.json
```

## 12 阶段
load → shellcompat → init → home → homeVideo → category → page2 → detail → play → playcheck → search → cover

## 特性
- 双壳模拟：Python 3.8 语法检查、curl_cffi 硬依赖拦截、核心方法重写检查、签名审计、init ext 原值注入
- 真机故障模式全覆盖：home 有分类无 list、category/search 空列表、JSON 不可序列化、vod 字段缺失、超时叠加
- 环境拦 vs 真故障自动区分，health_score 健康分 + diagnosis 根因建议
- 播放深检：m3u8 下钻分片真字节、okhttp UA、封面 magic bytes、localProxy 回源
- 代理辅助复测：`SPIDER_PROXY_PREFIX=https://your-proxy.example/`

## 目录
- `SKILL.md` 技能说明（AI Agent 触发与用法）
- `scripts/test_runner.py` 测试执行器
- `scripts/base/spider.py` 壳基类 stub（两壳方法集）
- `SHELL_COMPAT.md` 双壳兼容规范
- `examples/` 示例蜘蛛
- `tests/selftest.py` 自测

## 判定口径
正常只给全链实测通过；有分类数据空无网络证据=真故障；home 全空级联=环境拦；仅 playcheck 未过=待定性。
