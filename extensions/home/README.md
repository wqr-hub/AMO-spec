# amo.home 0.1.0 最小预览扩展

适配 Core 0.2.0 / 2026-11-11 实施基线。维护责任暂由当前 AMO 项目维护者承担；尚未建立正式命名空间注册机构。此扩展不是当前 home-app 已实现的声明。

`amo.home 0.1.0` 的 Manifest 和发布范围保持不变。2026-11-15 采纳的 Memory、Query、Observation 内容位于 [Profiles 草案](profiles/README.md)和 [RFC-0008](../../proposals/RFC-0008-home-0.2-profiles.md)，在评审完成前不构成 0.1.0 能力。

## 对象范围

- `amo.home:FAMILY`：家庭数据边界，identity.name 为家庭显示名；家庭本身不是 USER 或 ORGANIZATION Actor。
- `amo.home:SPACE`：房间、柜、冰箱、分层等空间，层级通过 LOCATED_IN 表达。
- `amo.home:ITEM_INSTANCE`：实际库存实例，名称、别名及外部身份在 identity；品类、品牌、库存等在 `extensions["amo.home"]`。

独立商品目录 ITEM、成员、提醒、购物单等留待后续扩展，不要求应用立即将其对象化。未来新增类型不能成为 Core Reader 拒绝整个对象的理由。

## 扩展字段

所有 Home 对象必须带 `extensions["amo.home"].extension_version="0.1.0"`，对象 schema_version 同为 `0.1.0`。ITEM_INSTANCE 必须带 inventory.quantity 和非空 inventory.unit；quantity 是有限非负数。业务属性 category、category_code、brand 可选。

item/space 必须通过 `amo.home:BELONGS_TO_FAMILY` 关系指向一个 FAMILY。物品最多一条直接 LOCATED_IN 指向 SPACE；无位置是允许状态。空间最多一个父 SPACE，空间关系不得形成环；同一家庭的不同空间可以同名，名称不是身份。

storage.space_id 是可选兼容投影；存在时必须与 LOCATED_IN 一致。数量在 inventory 中是权威值；本预览扩展不声明 state.values.quantity 投影，Home 对象不得输出该键。所有家庭关系与位置关系的目标如果暂未载入，Reader 可以保留未解析引用，但 Writer 执行移动前必须解析并授权。

## 能力与动作

- ADJUST_INVENTORY：设置绝对数量，不是增减 delta。输入为 quantity 和 unit，不隐式换算单位。
- MOVE_ITEM：输入为 to_space_id，不接受名称代替稳定 ID。

两种动作均使用命名空间 action_type，要求 expected_version；EXECUTE 要求幂等键。能力声明附 input_schema/output_schema 和风险等级；实际权限始终由 Policy 决定。

## 语义边界

- **记忆不是库存**：Memory 保存未来推理上下文，不是当前 State。位置记忆是历史陈述，不生成或覆盖 `amo.core:LOCATED_IN`。
- **查询不是写入**：空间内容、寻物和记忆检索均为只读。查询结果必须区分当前状态、确认记忆和相似候选，不能保留执行许可。
- **未知不等于不存在**：未授权、未同步或索引不完整时不得报告“家里不存在”，应返回明确的部分或拒绝原因。
- **撤回共享不是删除实体**：共享访问撤回、隐私撤回、同步墓碑和业务删除分别表达，不能只用一个状态或布尔值。
- **名称不是身份**：同一家庭不同空间可以同名。应用可施加更窄的命名规则，但导入外部合法同名空间时不得按名称合并或静默丢弃。
- **记录不是 Core Object**：Memory、Event、Asset、Region 和 Embedding Reference 使用独立记录身份和显式引用，不能复制为新的 Home 对象类型来规避 Core 记录语义。

上述解释不引入 `amo.home 0.2.0` 的强制字段。新增 Profile 的支持子集、版本和兼容声明仍待 RFC 接受。

## 演进与验证

Manifest 使用闭下界/开上界版本范围，当前只测试 0.2.0。升级必须记录迁移规则，不得只修改版本常量。

参见 [结构 Schema](../../schemas/extensions/home.schema.json)、[对象集合示例](../../examples/home/household.json)、[同名空间 fixture](../../examples/home/same-name-spaces.json)、[Profiles 草案](profiles/README.md)和 [实施基线](../../specification/implementation-baseline.zh-CN.md)。Schema 负责字段类型与必填，Validator 补关系基数、引用、空间环、存储投影、记录时间和 Profile 有限语义；授权、幂等、同步与事务由实际执行器验收。
