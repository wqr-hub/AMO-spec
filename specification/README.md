# 规范索引

`AMO-Core.md` 是当前唯一维护的 Core 规范正文。专题规范处于不同成熟阶段：正文中已冻结的 `MUST`、`SHOULD` 和 `MAY` 条款可以实施，但标注为提议或未定稿的部分不能作为完整认证依据。

| 文档 | 状态 | 说明 |
|---|---|---|
| [AMO-Core.md](AMO-Core.md) | Public Preview | Core V0.2.0 中文规范 |
| [implementation-baseline.zh-CN.md](implementation-baseline.zh-CN.md) | Preview Baseline | 2026-11-11 行为补充 |
| [AMO-Domain-Extension.md](AMO-Domain-Extension.md) | Draft | 扩展边界与 Manifest |
| [AMO-Agent.md](AMO-Agent.md) | Draft | Action、授权、审批与 Agent 边界 |
| [AMO-Package.md](AMO-Package.md) | Not specified | `.amo` Package 待定义事项 |
| [AMO-Security.md](AMO-Security.md) | Draft | 安全、隐私和信任边界 |
| [AMO-Synchronization.md](AMO-Synchronization.md) | Not specified | 同步与冲突解决待定义事项 |
| [AMO-Records.md](AMO-Records.md) | Draft | Memory、Event、Asset、Region 与 Embedding 配套记录 |

## 阅读规则

- 规范冲突时，以 `AMO-Core.md` 和 `implementation-baseline.zh-CN.md` 的较新、较具体约束为准。
- 专题文档只补充 Core 未完整定义的范围，不得静默放宽 Core 的强制条款。
- `archive/` 中的材料仅用于历史追溯，不是当前规范性来源。
- 每份专题文档都应链接相关 RFC；状态为 Draft 不代表已经通过维护者接受。
- `AMO-Records.md` 的 Schema 不提升 Core 版本，也不要求 `amo.home 0.1.0` 实现全部记录。

## 修改规范

文档条款、Schema、示例和测试应在同一变更中保持一致。影响身份、Action、扩展、Package、安全或同步语义的变更先走 [RFC 流程](../GOVERNANCE.md#rfc-流程)。
