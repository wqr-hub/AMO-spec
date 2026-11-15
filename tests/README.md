# 测试

| 目录 | 范围 | 当前状态 |
|---|---|---|
| [conformance](conformance/) | Schema、结构、Home、Draft Records/Profiles 和仓库一致性 | Preview |
| [interoperability](interoperability/) | 未知字段、第三方 relation ID 和同名空间身份保真 | Preview |
| Security suite | 授权、导入、审批、隔离和撤回行为 | Planned |

共享 JSON fixtures 当前位于 [examples/](../examples/README.md)，不另建重复的 `tests/fixtures/` 索引。

运行全部当前测试：

```sh
python -m unittest discover -s tests -v
```

测试通过只覆盖仓库中明确断言的行为。真实应用的并发、数据库事务、服务端授权、撤回传播和崩溃恢复必须由实现仓库提供证据。安全行为测试出现前不建立空占位目录。
