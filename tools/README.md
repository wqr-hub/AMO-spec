# 工具

| 工具 | 状态 | 说明 |
|---|---|---|
| [Validator](validator/) | Preview | 检查 Core、Home、Action、Result 与 Draft Records/Profiles |
| Converter | Planned | 应用 Schema 与 AMO 之间的迁移、ID 映射和损失报告 |
| Inspector | Planned | 对象、关系、扩展、引用与兼容声明诊断 |

所有工具默认不访问网络，不执行 Action，也不替代实现方的授权、事务或安全测试。

兼容入口 `tools/validate.py` 保留给已有脚本；新使用应调用 `tools/validator/validate.py` 或 `python -m tools.validator.validate`。

Converter 与 Inspector 在出现实际代码前不建立空目录。其边界分别由 [AMO-Records.md](../specification/AMO-Records.md)、[AMO-Package.md](../specification/AMO-Package.md)和 [RFC-0004](../proposals/RFC-0004-package-format.md)约束。
