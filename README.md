# AMO Standard

AMO（AI Managed Object）是面向 AI 系统与 Agent 的通用对象语言。项目采用 **Open Standard, Open Ecosystem**：Core 可免费用于个人、团队和商业产品，商业价值来自企业工具、官方认证、托管服务和技术支持。

> 当前状态：`AMO Core V0.2.0` 公开预览版。规范、Schema 和测试可共同用于早期实现与评审，但本仓库尚未发布正式认证套件，也不表示任何应用已经通过一致性验收。

## 从这里开始

- [AMO Core 中文规范](specification/AMO-Core.md)：当前唯一维护的规范正文。
- [实施基线](specification/implementation-baseline.zh-CN.md)：V0.2.0 预览版的补充行为约束。
- [Home Extension](extensions/home/README.md)：`amo.home` 0.1.0 最小领域扩展。
- [Home Profiles 草案](extensions/home/profiles/README.md)：Memory、Query 和 Observation 的 0.2.0 提案。
- [配套记录 Schema](specification/AMO-Records.md)：Memory、Evidence、Event、Asset、Region 与 Embedding 草案。
- [对象、Action 与扩展示例](examples/README.md)：可运行校验的 JSON 夹具。
- [注册表](registries/README.md)：对象类型、关系、能力、证据、事件和扩展标识。
- [商业模式](COMMERCIAL.md)、[许可](LICENSE)与[商标政策](TRADEMARK.md)。
- [路线图](ROADMAP.md)、[治理](GOVERNANCE.md)与[贡献指南](CONTRIBUTING.md)。

## 仓库结构

```text
.
├── README.md
├── LICENSE
├── TRADEMARK.md
├── COMMERCIAL.md
├── CONTRIBUTING.md
├── GOVERNANCE.md
├── ROADMAP.md
├── CHANGELOG.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── LICENSES/         CC BY 4.0 与 Apache-2.0 正式文本
├── .github/          CI、Issue 与 PR 模板
├── .agents/          项目级维护 Skill
├── specification/   Core 与专题规范的唯一维护位置
├── schemas/         Core、扩展记录与 Profile JSON Schema
├── registries/      稳定标识符的预览注册表
├── extensions/      已发布扩展与预留命名空间索引
├── examples/        可校验的 Core、Home、Agent 与记录 fixtures
├── sdk/             Python、TypeScript 与 Dart SDK 规划
├── tools/           Validator 与计划中的 Converter/Inspector
├── tests/           一致性与互操作测试
├── proposals/       初始 RFC 草案
└── requirements-dev.txt
```

该布局采用 Core 规范 §23 的建议结构，但首个公开预览版不保留仅含 Planned 或二次跳转文档的空目录。尚未出现的 SDK、Package、Agent Schema 和工具由顶层索引记录，正式代码或 Schema 加入时再建立目录。

本地 `internal/` 初创规划区被 `.gitignore` 排除，不属于公开仓库结构。

## 本地校验

需要 Python 3.10+。Validator 不访问网络，也不执行 Action。

```sh
python3 -m venv /tmp/amo-v02-venv
/tmp/amo-v02-venv/bin/pip install -r requirements-dev.txt

/tmp/amo-v02-venv/bin/python tools/validator/validate.py \
  --kind bundle examples/home/household.json
/tmp/amo-v02-venv/bin/python tools/validator/validate.py \
  --kind action examples/home/adjust-inventory.action.json
/tmp/amo-v02-venv/bin/python tools/validator/validate.py \
  --kind result --request examples/home/adjust-inventory.action.json \
  examples/home/adjust-inventory.result.json
/tmp/amo-v02-venv/bin/python -m unittest discover -s tests -v
```

`tools/validate.py` 保留为兼容入口。静态校验只覆盖结构、版本、关系及部分 Home 语义；授权、并发、事务、幂等恢复和迁移保真仍需实现方证明。

## 当前边界

- `.amo` Package、Agent 传输、同步算法、正式认证套件和完整独立记录 Schema 尚未定稿。
- 2026-11-15 已采纳 home-app 的家庭记忆、只读查询、观察与撤回建议；新增 Profiles 仍为 Draft，未升级 `amo.home`。
- JSON Schema 会保留未知字段和未知扩展，但“可读取”不等于“可执行”。
- `amo.home` 是预览扩展；Home 规范中的策略示例不构成可直接用于生产环境的权限配置。
- 英文规范尚未逐条同步 2026-11-11 实施基线；冲突时以中文规范和实施基线为准。
- 当前没有开放付费计划或官方认证报名，也不公布套餐价格；商业边界见 [COMMERCIAL.md](COMMERCIAL.md)。

已知限制与发布门槛见 [Core §27](specification/AMO-Core.md#27-v02-公开预览版的已知限制) 和 [CHANGELOG.md](CHANGELOG.md)。

## 参与方式

规范变更应先讨论问题与兼容性，再通过 [RFC 流程](GOVERNANCE.md#rfc-流程)提交提案。Schema、示例和测试必须一起更新。安全问题请按 [SECURITY.md](SECURITY.md) 的方式私密报告。

规范文档采用 CC BY 4.0，Schema、代码、测试和示例采用 Apache License 2.0；两者均允许商业使用。AMO 名称、Logo 和认证标识适用独立的 [TRADEMARK.md](TRADEMARK.md)，商业服务边界见 [COMMERCIAL.md](COMMERCIAL.md)。

项目级维护技能位于 `.agents/skills/amo-project-maintainer/`，用于在修改公开内容前检查内部规划隔离、版本边界、文档结构和测试要求。
