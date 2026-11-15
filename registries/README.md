# AMO Registries

注册表为对象类型、关系、能力、证据、事件和扩展提供稳定的预览索引。注册表条目不授予权限，也不表示实现已经支持或通过认证。

| 注册表 | 文件 |
|---|---|
| 对象类型 | [object-types/registry.json](object-types/registry.json) |
| 关系类型 | [relation-types/registry.json](relation-types/registry.json) |
| 能力 | [capabilities/registry.json](capabilities/registry.json) |
| 证据类型 | [evidence-types/registry.json](evidence-types/registry.json) |
| 事件类型 | [event-types/registry.json](event-types/registry.json) |
| 扩展 | [extensions/registry.json](extensions/registry.json) |

## 条目规则

- `id` 在对应注册表内唯一，推荐使用命名空间格式 `amo.<domain>:NAME`。
- `status` 表示生命周期，不代表安全审查结论。
- `since` 使用 `MAJOR.MINOR.PATCH`，`deprecated_since` 和 `replaced_by` 只在适用时出现。
- 条目应链接到定义它的规范、扩展或 Manifest。
- 删除稳定标识符属于不兼容变更；优先标记 `DEPRECATED` 并给出替代项。

机器检查使用 [registry.schema.json](registry.schema.json)。成为正式注册表前，仍需确定命名空间所有权、评审、撤销和签名流程。
