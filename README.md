# Enterprise Knowledge QA — Model 24 企业知识库问答

基于给定文档片段回答问题，逐句标注出处编号，无依据明确说文档未提及。铁律：只用给定片段，不用外部知识补答案，不编造数字条款。

> **基座说明（重要）**：设计参考 BGE / sentence-transformers 嵌入检索方向 (HF下载量最高品类) + Qwen3.8-27B 生成；2026-12-15 试跑实际使用天翼 Xing4.1-Preview 近似通道。本仓是提示词 + 工具原型，**不是训练好的模型权重**，不冒充设计基座已跑通。

## 为什么选这个方向
HF下载榜前五3个是嵌入/重排，RAG是企业真正落地的实用方向；带出处防幻觉是付费关键。

## 实测
见 [docs/grading.md](docs/grading.md) 与 docs/results.json（合成题目，5题）。

## 用法
```bash
MODEL_API_BASE=https://<openai-compatible-endpoint>/v1 MODEL_NAME=<model> MODEL_API_KEY=<key> python3 run.py "你的输入"
```
Key 只走环境变量，不进仓库。系统提示词见 [system_prompt.txt](system_prompt.txt)。

## 目标客户 / 交付形态 / 变现路径
- 目标客户：中小企业、律所/会计/客服知识库、内部培训
- 交付形态：提示词包+单文件工具 → 私有知识库部署
- 变现路径：私有部署、按文档量建库服务、API

## 作者与版权 / Authors & Copyright
**wdd** — 设计、试跑、实测与维护。

Copyright (c) 2026 wdd。本项目按 [MIT License](LICENSE) 授权；再分发须保留版权与许可声明并署名原作者。基座模型权重归其权利人，本仓不含权重，见 [NOTICE](NOTICE)。
## v0.2 独立升级 (2026-12-15, wdd)
参考混合检索/重排RAG（只学方法），独立差异：`validate.py`逐句查引用覆盖，冲突片段双标不裁决，无依据不补答，防幻觉可量化。

## v0.3 升级方案 (2026-12-26, wdd)
BM25+字n-gram语义代理+RRF融合+引用校验+拒答，方案见
[docs/upgrade-plan-v03.md](docs/upgrade-plan-v03.md)。未执行未跑分。
