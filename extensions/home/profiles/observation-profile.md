# Home Observation Profile

- 状态：Draft
- 建议版本：`amo.home 0.2.0`
- 相关记录：[Asset](../../../schemas/core/asset.schema.json)、[Region](../../../schemas/core/region.schema.json)、[Evidence](../../../schemas/core/evidence.schema.json)
- Schema：[observation.schema.json](../../../schemas/extensions/home/observation.schema.json)

## 1. 目的

Observation Profile 描述家庭图像、区域、物品观察和证据之间的稳定关联。它不定义图像识别模型、推理提示词或应用特征指纹算法。

## 2. Asset 与 Region

- Asset 必须使用稳定 `asset_id` 和可验证内容摘要。
- Region 必须引用 `asset_id`，并声明坐标系统、原点、方向和单位。
- 当前草案使用 0–1 normalized bbox；其他坐标必须在导入时转换或显式保留，不得假设所有实现使用 0–1000。
- 一个图片可以包含多个 Region 和多个物品，整图或区域名称都不能自动代表对象身份。
- Region 不是 Core Object。需要与对象关联时，使用明确记录引用，不能复用仅为 object ID 设计的 Relation 字段。

## 3. Observation

Observation 至少应包含：

- `observation_id`。
- 家庭稳定 ID。
- `asset_id` 与 Region 列表。
- Region 到对象、标签或待解析引用的明确关系。
- 检测或观察主体、模型信息、观察时间和记录时间。
- Evidence 引用。

观察结果不等于用户确认的事实。模型置信度不能代替确认，也不能直接推进库存或关系版本。

## 4. 导入与检索

- 包内 Asset 丢失、Region 引用损坏或异步快照不完整时，必须报告部分结果，不能仅凭测试标题标记完整可移植。
- Embedding Reference 必须保留 Asset/Region 来源、模型签名和预处理版本。
- 相同维度不表示向量兼容；模型不可用或索引需重建时，应保留记录并标记检索不可用。
- 撤回共享附件后必须撤销对应共享索引和访问，但不能删除其他家庭或私有上下文中的合法副本。

## 5. 未决问题

- bbox 旋转、裁剪、多页和视频时间轴。
- Region 与同一照片内重复物品的实体解析规则。
- Observation 是否应拥有独立版本。
- Asset/Region 在 `.amo` Package 中的资源寻址和完整性验证。
