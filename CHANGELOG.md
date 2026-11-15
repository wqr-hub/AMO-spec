# 修订记录

## Unreleased / 开放标准商业化与目录精简 2026-11-15

- 采纳 Open Standard, Open Ecosystem 商业模式：Core 免费用于个人、团队及商业产品，企业工具、认证、托管和技术服务收费。
- 新增 `COMMERCIAL.md` 与 `TRADEMARK.md`；明确认证付费购买审核和品牌权益，不购买测试通过结论。
- 将组件化许可从提案转为生效规则，加入 CC BY 4.0 与 Apache License 2.0 正式文本。
- 在治理规则中区分技术规范决策和认证商业决策，加入利益冲突、复审和撤销边界。
- 新增本地 `internal/` 初创规划区并加入 Git 忽略规则；公开商业文档不再发布未定价格。
- 新增项目级 `amo-project-maintainer` Skill 和内部/公开边界检查脚本。
- 清理公开迁移报告中的本地绝对路径和用户名链接。
- 删除仅含 Planned 或二次跳转的占位 README，将 SDK、工具、扩展、Schema 和测试规划收敛到顶层主索引。
- 将三份 home-app 历史报告和验收材料收进不进入 Git 的 `internal/migration/home-app/`，公开仓库不再包含迁移目录。

## Unreleased / 仓库结构初始化

- 按 Core §23 建立 `specification/`、`registries/`、`examples/`、`sdk/`、`tools/`、`tests/` 和 `proposals/` 结构。
- 将中文 `AMO Core V0.2.0` 作为 `specification/AMO-Core.md` 的唯一维护正文，并删除根目录旧路径入口。
- 归档较早英文草案与 V0.1.1 材料。
- 新增组件许可、治理、贡献、路线图、安全策略和行为准则。
- 新增对象类型、关系、能力、证据、事件和扩展预览注册表。
- 新增 Core/Agent 示例、无效示例、RFC-0001 至 RFC-0007 草案和 GitHub Issue/PR 模板。
- 将 Validator 和一致性测试移入建议目录，保留旧命令兼容入口。

## Unreleased / home-app 回馈采纳 2026-11-15

- 采纳家庭记忆、只读查询、变更 Event、图像区域、Embedding 兼容、多端撤回和迁移保真建议。
- 新增 `AMO-Records.md` 及 Memory、Evidence、Event、Asset、Region、Embedding Reference Draft Schema。
- 新增 `amo.home 0.2.0` Memory、Query、Observation Profile 草案与 RFC-0008；未修改 0.1.0 Manifest。
- 在 Home 文档中固化“记忆不是库存、查询不是写入、撤回共享不是删除实体、名称不是身份”。
- 新增同名空间、Memory、Query、Observation、Event、Asset/Region 和 Embedding 正负 fixtures。
- Validator 新增对应记录类型、时间/版本顺序、坐标边界、完整性及来源检查。
- 将跨领域事项同步到 RFC-0001 至 RFC-0007。

## 0.2.0 公开预览实施基线修订 / 2026-11-11

这是未稳定发布草案的实施基线修订，新增行为约束并非纯勘误。后续实施方 MUST 记录修订日期与实际支持范围，不能仅凭 `amo_version=0.2.0` 区分旧草案和本基线。

- 统一 Core 必填字段，修正不完整对象示例和 Home 类型映射。
- 明确领域权威数据与状态投影边界，统一风险枚举与扩展版本区间。
- 加强版本原子检查、可信 Actor、审批绑定、幂等冲突及故障恢复要求。
- 明确身份保留、未知数据保真、迁移报告与关系恢复验收边界。
- 新增 amo.home 0.1.0 最小扩展、四个 JSON Schema、完整示例、本地 Validator 和回归测试。
- 新增 home-app 改造对照清单；未修改 home-app 代码、配置或数据库。
- 英文草案加滞后声明，完整翻译同步仍待完成。

后续稳定发布前，应分配可区分的发布版本或不可变发布标识，并完成双语、Schema、示例和行为套件同步。当前未建立签名发布或正式认证流程。
