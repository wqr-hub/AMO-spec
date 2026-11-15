# 路线图

本路线图来自 Core §25，并补充当前仓库状态。日期与发布标签在维护者确认前不构成承诺。

| 阶段 | 目标 | 当前状态 | 主要缺口 |
|---|---|---|---|
| 1 | Core 标准统一 | 公开预览 | 完整双语同步、正式 Schema 审查、扩展注册流程 |
| 2 | Agent 互操作 | 部分草案 | Agent 传输、审批记录、错误注册表、行为测试 |
| 3 | Package 与安全 | 仅边界 | `.amo` Package、签名、加密、导入事务 |
| 4 | SDK 与 Validator | 预览工具 | Python SDK、TypeScript/Dart SDK、Converter、跨语言夹具 |
| 5 | 生态系统 | 规划 | 公共注册表、更多领域扩展、跨 Agent 演示 |

## 阶段 1：Core 标准统一

- 维护 `AMO Core V0.2.0` 中文规范和实施基线。
- 完成 Core、Action Request/Result 与 Home Extension Schema 的公开评审。
- 评审 Memory、Event、Asset、Region 和 Embedding Reference 配套记录 Schema。
- 评审 `amo.home 0.2.0` Memory、Query 和 Observation Profile，同时保持 0.1.0 fixtures。
- 将对象类型、关系、能力、证据、事件和扩展标识纳入注册表。
- 建立无效示例、文档链接检查和仓库结构检查。

## 阶段 2：Agent 互操作

- 定稿 Action Contract 与授权、审批模型。
- 补充幂等键作用域、载荷指纹、保留期限和故障恢复语义。
- 形成 `AMO-Agent.md` 与 Agent 传输边界。
- 定义 Home Query 的发现、只读调用、来源区分和完整性声明。
- 增加授权拒绝、版本冲突、重放和并发测试。

## 阶段 3：Package 与安全

- 定义 `.amo` 归档布局、Manifest、校验和与导入事务。
- 定义签名、发布者身份和可选加密要求。
- 定义 Asset/Region 资源寻址、坐标转换和包内完整性。
- 增加路径遍历、解压炸弹、超大载荷和恶意扩展测试。

## 阶段 4：开发者工具

- 发布 Python SDK，覆盖对象、关系、Action 和保真导出。
- 增加 TypeScript 与 Dart SDK。
- 建立 Extension Validator、Migration Converter 和 Inspector。
- 发布可跨实现复用的 conformance fixtures。

## 阶段 5：开放生态

- 建立公开扩展注册和撤销流程。
- 验证 Home、Vehicle、Industrial、Enterprise 等扩展。
- 发布跨 Agent、跨应用的对象理解与授权操作演示。
- 建立可复现的 AMO Compatible / Certified 审核和复审流程。
- 发布官方生态目录、认证合作伙伴和撤销机制。

## 商业化轨道

商业模式采用开放标准加增值服务，见 [COMMERCIAL.md](COMMERCIAL.md)。

| 轨道 | 不收费 | 收费 |
|---|---|---|
| Open Core | Core、Schema、基础 Validator、基础测试集 | 无 |
| Professional | 文档和社区支持 | 企业工具、迁移、私有部署、咨询与 SLA |
| Certified | 公开测试与自测声明 | 官方审核、证书、复审和品牌权益 |

推进顺序：

1. 保持 Core 开放许可和基础工具可用。
2. 将认证标准、测试范围和撤销规则纳入公开治理。
3. 建立企业级 Validator/TCK 与迁移工具。
4. 在有真实需求和安全基础后开放托管、私有化与认证服务。

## 立即优先级

1. 通过 RFC-0001 至 RFC-0003 澄清 Core 身份、Action 和扩展边界，并评审 RFC-0008 Home Profiles。
2. 将预览测试扩展到真实参考实现的事务、授权和迁移行为。
3. 完成 Package、Agent 和安全专题规范的最低可实施版本。
4. 在开放认证服务前完成商标注册确认、维护者披露、认证标准和复审流程。
