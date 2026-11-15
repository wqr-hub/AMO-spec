# SDKs

| SDK | 优先级 | 状态 | 计划范围 |
|---|---|---|---|
| Python | P0 | Planned | 对象、记录、Action、保真 JSON、Validator/Converter 接口 |
| TypeScript | P1 | Planned | Web/Agent Core 类型、Schema 校验、Action 与查询接口 |
| Dart | P1 | Planned | Flutter 对象模型、关系图、Action、扩展与迁移适配 |

SDK 应复用本仓库 Schema 与 fixtures，避免各自维护不兼容的对象模型。当前没有可发布包，也不建立仅含 Planned 文档的空语言目录。

共同要求：

- 保留未知字段、未知扩展和未解析引用。
- 不把 Capability、Schema 通过或 SDK 类型成功解释为授权。
- 不固定 REST、MCP、数据库或向量存储。
- 版本声明必须区分 Core、扩展 Profile、Package 和 SDK。
