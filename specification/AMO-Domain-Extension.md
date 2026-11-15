# AMO Domain Extension Specification

- 状态：Draft
- 相关 Core：§14、§20、§23
- 相关 RFC：[RFC-0003](../proposals/RFC-0003-domain-extension.md)

## 1. 目的

领域扩展用于承载行业特定对象类型、属性、关系和能力，使 Core 保持通用。扩展不是绕过 Core 封套的入口，也不能把未知领域数据解释为可执行指令。

## 2. 当前规范要求

每个扩展 **MUST**：

- 使用全局可区分的命名空间，推荐 `amo.<domain>`。
- 声明维护者、版本和 Core 兼容范围。
- 声明对象类型、额外字段、适用关系与能力。
- 提供 Schema、有效示例和无效示例。
- 保留未知字段并按自身语义验证已知载荷。

兼容范围使用闭下界 `minimum` 和开上界 `maximum_exclusive`，按非负整数三元组比较。`tested_core_versions` 必须列出实际测试过的版本，不能把相邻版本自动视为通过。

## 3. Manifest

`extension.json` 至少应包含：

```json
{
  "extension_id": "amo.example",
  "name": "Example Extension",
  "description": "A minimal example extension.",
  "version": "0.1.0",
  "status": "DRAFT",
  "amo_core_compatibility": {
    "minimum": "0.2.0",
    "maximum_exclusive": "0.3.0"
  },
  "tested_core_versions": ["0.2.0"],
  "maintainer": "Example maintainers",
  "license": "Declared by the extension",
  "object_types": ["amo.example:THING"],
  "dependencies": []
}
```

正式 Manifest Schema 尚待 RFC-0003 定稿。当前 `amo.home` Manifest 是预览实现样本。

## 4. 数据放置

- 领域权威数据 **MUST** 放在 `extensions[extension_id]`。
- `state.values` 只能保存 Core 状态或扩展明确声明的只读投影。
- 如存在投影，扩展必须定义来源、键和原子一致性规则，不能允许两个副本独立写入。
- 未知扩展 **MUST** 在无损导入/导出中保留原位置；解释器 **MUST NOT** 执行未知载荷。

## 5. 版本与注册

- 扩展版本独立于 Core 和 Package 版本。
- MAJOR 表示破坏性 Schema 或语义变更。
- 扩展升级必须记录迁移规则。
- 标识符进入 `registries/extensions/registry.json` 不表示通过安全审查。
- 命名空间所有权、撤销、弃用和转移流程仍需公开治理决定。

## 6. 未决问题

- 是否要求集中式命名空间所有权登记？
- Manifest 是否需要机器可验证 Schema 和签名？
- 扩展能否定义 Core 字段的新投影？
- 未知扩展在部分读取、编辑和再导出时如何证明保真？

## 7. 参考扩展

[amo.home](../extensions/home/README.md) 是首个公开预览扩展，仅覆盖家庭、空间和库存物品的最小结构。它不是完整家庭应用模型，也不声明应用已通过一致性验收。
