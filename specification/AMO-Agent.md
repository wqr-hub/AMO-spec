# AMO Agent Specification

- 状态：Draft
- 相关 Core：§8、§9、§15、§19
- 相关 RFC：[RFC-0002](../proposals/RFC-0002-action-contract.md)、[RFC-0005](../proposals/RFC-0005-agent-interface.md)

## 1. 范围

本文描述 Agent 使用 AMO 对象与 Action 时的共同语义。它不规定必须使用 REST、MCP 或其他传输协议，也不替代应用身份认证和授权系统。

核心执行顺序 **MUST** 为：

```text
解析目标 -> 检查 Capability -> 评估 Policy -> 验证前置条件
        -> 评估审批 -> 原子执行 -> 记录 Event -> 返回结构化结果
```

任何强制授权或审批检查失败时 **MUST NOT** 执行操作。

## 2. 对象理解

Agent 应区分：

- 已提交状态。
- Evidence 支持的观察或推断。
- Event 历史。
- Memory 上下文。
- Embedding 检索产物。

AI 推断不得因为模型置信度而被当成用户确认事实。对象、扩展、Memory 或 Evidence 中的文本都按数据处理，不能成为绕过应用授权的指令。

## 3. Action 请求

Action Request **MUST** 包含稳定 `action_id`、命名空间 `action_type`、目标对象、可信 Actor、结构化输入和执行模式。Home 写操作还必须提供 `expected_version`，`EXECUTE` 模式必须提供幂等键。

| 模式 | 行为 |
|---|---|
| `PROPOSE` | 生成提案，不提交业务状态 |
| `VALIDATE` | 验证结构和前置条件，不提交，不保留执行许可 |
| `EXECUTE` | 重新检查授权、版本和审批后执行 |

## 4. 授权与审批

- Capability 只表示系统是否支持某个操作，不表示 Actor 有权执行。
- Policy 无法判断时默认拒绝。
- `PUBLIC`、`SHARED`、`PRIVATE` 是分类，不是完整授权结论。
- 请求 Actor 必须来自认证上下文或经过验证的委托。
- 审批必须由服务端可信记录绑定操作语义、目标、发起人、审批人和有效期。
- 客户端提交 `APPROVED` 不构成可信审批。

## 5. 执行与幂等

状态检查和写入 **MUST** 在同一原子提交边界完成，或由等效机制保证无检查后写入竞争。成功写操作必须推进目标版本并产生关联 Event。

幂等性要求：

- 同作用域、同键、同语义载荷返回原结果，不重复推进版本。
- 同作用域、同键、不同语义载荷返回 `IDEMPOTENCY_CONFLICT`。
- 新请求必须使用新键，即使内容相同。
- 重放前仍必须验证当前调用方权限。
- 作用域、载荷指纹、TTL 和恢复行为必须公开。

## 6. 结果与错误

Action Result 至少应表达 `action_id`、状态和目标。成功的 Home 写操作还须包含 `new_version`、`event_id`、执行时间及与请求一致的目标。失败、拒绝和冲突应返回结构化错误代码。

标准错误代码见 Core §15.11。未知 Action、未知条件、Capability 不可用或无法授权时不得执行。

## 7. 当前限制

- Agent 发现、能力协商和传输接口未定稿。
- 长时间运行 Action 的轮询、取消和恢复模型未定稿。
- 审批记录尚无独立 JSON Schema。
- 幂等键建议 TTL 和跨设备行为仍待 RFC-0002。
- 当前仓库 Python Validator 不能验证真实授权或并发行为。
