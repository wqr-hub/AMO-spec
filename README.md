# AMO Standard

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

## English

AMO (AI Managed Object) is a common object language for AI systems and Agents. The project follows **Open Standard, Open Ecosystem**: Core is free for personal, team, and commercial use, while commercial value comes from enterprise tools, official certification, hosting, and technical services.

> Status: `AMO Core V0.2.0` Public Preview. The specification, schemas, and tests support early implementation and review, but the project has not released a formal certification suite and no application is represented as conformant.

### Start Here

- [AMO Core Specification](specification/AMO-Core.md): canonical Core text.
- [Implementation Baseline](specification/implementation-baseline.md): supplemental V0.2.0 behavior requirements.
- [Home Extension](extensions/home/README.md): minimal `amo.home 0.1.0` extension.
- [Home Profiles Draft](extensions/home/profiles/README.md): proposed `0.2.0` Memory, Query, and Observation Profiles.
- [Companion Record Schemas](specification/AMO-Records.md): Draft Memory, Evidence, Event, Asset, Region, and Embedding structures.
- [Examples](examples/README.md): executable JSON fixtures.
- [Registries](registries/README.md): preview object, relation, capability, evidence, event, and extension identifiers.
- [Commercial Model](COMMERCIAL.md), [License](LICENSE), and [Trademark Policy](TRADEMARK.md).
- [Roadmap](ROADMAP.md), [Governance](GOVERNANCE.md), and [Contributing](CONTRIBUTING.md).

### Repository Structure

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
├── LICENSES/         Full CC BY 4.0 and Apache-2.0 texts
├── .github/          CI, Issue, and PR templates
├── .agents/          Project maintenance Skill
├── specification/   Core and topic specifications
├── schemas/         Core, record, and Profile JSON Schemas
├── registries/      Preview identifier registries
├── extensions/      Published extensions and reserved namespaces
├── examples/        Core, Home, Agent, and record fixtures
├── sdk/             Planned Python, TypeScript, and Dart SDKs
├── tools/           Validator and planned Converter/Inspector
├── tests/           Conformance and interoperability tests
├── proposals/       RFC drafts
└── requirements-dev.txt
```

The layout follows the recommendation in Core §23, but this preview does not keep empty directories or Planned-only READMEs. `internal/` is a local planning area excluded by `.gitignore` and is not part of the public repository.

### Local Validation

Python 3.10+ is recommended. The Validator does not access the network or execute Actions.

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

`tools/validate.py` remains a compatibility entry point. Static validation covers structure, versions, relations, and limited Home semantics. Authorization, concurrency, transactions, idempotency recovery, and migration fidelity remain implementation requirements.

### Current Boundaries

- `.amo` Package, Agent transport, synchronization algorithms, formal certification, and complete independent record schemas are not finalized.
- Memory, Query, and Observation Profiles adopted from reference-implementation feedback are Draft and do not raise `amo.home` from `0.1.0`.
- JSON schemas preserve unknown fields and extensions, but readable data is not executable data.
- The `amo.home` policy examples are not production authorization configurations.
- The project does not currently publish plan prices or open paid certification enrollment. See [COMMERCIAL.md](COMMERCIAL.md).

Known limitations are recorded in [Core §27](specification/AMO-Core.md#27-known-limitations-of-v02-public-preview) and [CHANGELOG.md](CHANGELOG.md).

### Participation

Discuss problems and compatibility before proposing an RFC through the [governance process](GOVERNANCE.md#rfc-process). Schemas, examples, and tests change together. Report security issues according to [SECURITY.md](SECURITY.md).

Specification documents use CC BY 4.0; schemas, code, tests, and examples use Apache License 2.0. Both permit commercial use. AMO names, logos, and certification marks follow the separate [TRADEMARK.md](TRADEMARK.md). Commercial service boundaries are in [COMMERCIAL.md](COMMERCIAL.md).

The project maintenance Skill is under `.agents/skills/amo-project-maintainer/` and checks internal/public isolation, version boundaries, structure, language policy, and tests before changes.

## 简体中文

AMO（AI Managed Object，AI 管理对象）是面向 AI 系统与 Agent 的通用对象语言。项目采用 **Open Standard, Open Ecosystem（开放标准、开放生态）**：Core 可免费用于个人、团队和商业产品，商业价值来自企业工具、官方认证、托管服务和技术支持。

> 状态：`AMO Core V0.2.0` 公开预览版。规范、Schema 和测试可用于早期实现与评审，但项目尚未发布正式认证套件，也不表示任何应用已经通过一致性验收。

### 从这里开始

- [AMO Core 规范](specification/AMO-Core.md)：Core 正文的唯一维护版本。
- [实施基线](specification/implementation-baseline.md)：V0.2.0 补充行为要求。
- [Home 扩展](extensions/home/README.md)：最小 `amo.home 0.1.0` 扩展。
- [Home Profiles 草案](extensions/home/profiles/README.md)：提议中的 `0.2.0` Memory、Query 和 Observation Profile。
- [配套记录 Schema](specification/AMO-Records.md)：Draft Memory、Evidence、Event、Asset、Region 和 Embedding 结构。
- [示例](examples/README.md)：可执行 JSON fixtures。
- [注册表](registries/README.md)：预览对象、关系、能力、证据、事件和扩展标识。
- [商业模式](COMMERCIAL.md)、[许可](LICENSE)和[商标政策](TRADEMARK.md)。
- [路线图](ROADMAP.md)、[治理](GOVERNANCE.md)和[贡献指南](CONTRIBUTING.md)。

### 仓库结构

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
├── .agents/          项目维护 Skill
├── specification/   Core 与专题规范
├── schemas/         Core、记录与 Profile JSON Schema
├── registries/      预览标识注册表
├── extensions/      已发布扩展与预留命名空间
├── examples/        Core、Home、Agent 与记录 fixtures
├── sdk/             规划中的 Python、TypeScript 与 Dart SDK
├── tools/           Validator 与规划中的 Converter/Inspector
├── tests/           一致性与互操作测试
├── proposals/       RFC 草案
└── requirements-dev.txt
```

该布局采用 Core §23 的建议，但预览版不保留空目录或仅含 Planned 内容的 README。`internal/` 是由 `.gitignore` 排除的本地规划区，不属于公开仓库。

### 本地校验

推荐 Python 3.10+。Validator 不访问网络，也不执行 Action。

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
/tmp/amo-v02-venv/bin/python .agents/skills/amo-project-maintainer/scripts/check_public_repo.py
```

`tools/validate.py` 保留为兼容入口。静态校验只覆盖结构、版本、关系和有限 Home 语义；授权、并发、事务、幂等恢复和迁移保真仍由实现方负责。

### 当前边界

- `.amo` Package、Agent 传输、同步算法、正式认证和完整独立记录 Schema 尚未定稿。
- 从参考实现反馈采纳的 Memory、Query 和 Observation Profiles 仍为 Draft，未将 `amo.home` 从 `0.1.0` 升级。
- JSON Schema 会保留未知字段和扩展，但“可读取”不等于“可执行”。
- `amo.home` 策略示例不是生产授权配置。
- 当前不公布套餐价格，也不开放付费认证报名。见 [COMMERCIAL.md](COMMERCIAL.md)。

已知限制见 [Core §27](specification/AMO-Core.md#27-known-limitations-of-v02-public-preview) 和 [CHANGELOG.md](CHANGELOG.md)。

### 参与方式

规范变更应先说明问题和兼容性，再通过[治理流程](GOVERNANCE.md#rfc-process)提交 RFC。Schema、示例和测试必须同步更新。安全问题按 [SECURITY.md](SECURITY.md) 报告。

规范文档采用 CC BY 4.0；Schema、代码、测试和示例采用 Apache License 2.0，两者均允许商业使用。AMO 名称、Logo 和认证标识适用独立的 [TRADEMARK.md](TRADEMARK.md)，商业服务边界见 [COMMERCIAL.md](COMMERCIAL.md)。

项目维护 Skill 位于 `.agents/skills/amo-project-maintainer/`，会在改动前检查内部/公开隔离、版本边界、结构、语言政策和测试。

## 繁體中文

AMO（AI Managed Object，AI 管理物件）是面向 AI 系統與 Agent 的通用物件語言。專案採用 **Open Standard, Open Ecosystem（開放標準、開放生態）**：Core 可免費用於個人、團隊與商業產品，商業價值來自企業工具、官方認證、託管服務與技術支援。

> 狀態：`AMO Core V0.2.0` 公開預覽版。規範、Schema 與測試可用於早期實作與審查，但專案尚未發布正式認證套件，也不表示任何應用已通過一致性驗收。

### 從這裡開始

- [AMO Core 規範](specification/AMO-Core.md)：Core 正文的唯一維護版本。
- [實作基線](specification/implementation-baseline.md)：V0.2.0 補充行為要求。
- [Home 擴充](extensions/home/README.md)：最小 `amo.home 0.1.0` 擴充。
- [Home Profiles 草案](extensions/home/profiles/README.md)：提議中的 `0.2.0` Memory、Query 與 Observation Profile。
- [配套紀錄 Schema](specification/AMO-Records.md)：Draft Memory、Evidence、Event、Asset、Region 與 Embedding 結構。
- [範例](examples/README.md)：可執行 JSON fixtures。
- [登錄表](registries/README.md)：預覽物件、關係、能力、證據、事件與擴充識別碼。
- [商業模式](COMMERCIAL.md)、[授權](LICENSE)與[商標政策](TRADEMARK.md)。
- [路線圖](ROADMAP.md)、[治理](GOVERNANCE.md)與[貢獻指南](CONTRIBUTING.md)。

### 儲存庫結構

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
├── LICENSES/         CC BY 4.0 與 Apache-2.0 正式文本
├── .github/          CI、Issue 與 PR 範本
├── .agents/          專案維護 Skill
├── specification/   Core 與專題規範
├── schemas/         Core、紀錄與 Profile JSON Schema
├── registries/      預覽識別碼登錄表
├── extensions/      已發布擴充與保留命名空間
├── examples/        Core、Home、Agent 與紀錄 fixtures
├── sdk/             規劃中的 Python、TypeScript 與 Dart SDK
├── tools/           Validator 與規劃中的 Converter/Inspector
├── tests/           一致性與互通性測試
├── proposals/       RFC 草案
└── requirements-dev.txt
```

此配置採用 Core §23 的建議，但預覽版不保留空目錄或僅含 Planned 內容的 README。`internal/` 是由 `.gitignore` 排除的本地規劃區，不屬於公開儲存庫。

### 本地驗證

建議使用 Python 3.10+。Validator 不存取網路，也不執行 Action。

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
/tmp/amo-v02-venv/bin/python .agents/skills/amo-project-maintainer/scripts/check_public_repo.py
```

`tools/validate.py` 保留為相容入口。靜態驗證只涵蓋結構、版本、關係與有限 Home 語意；授權、並行、交易、冪等恢復與遷移保真仍由實作方負責。

### 目前邊界

- `.amo` Package、Agent 傳輸、同步演算法、正式認證與完整獨立紀錄 Schema 尚未定稿。
- 從參考實作回饋採納的 Memory、Query 與 Observation Profiles 仍為 Draft，未將 `amo.home` 從 `0.1.0` 升級。
- JSON Schema 會保留未知欄位與擴充，但「可讀取」不等於「可執行」。
- `amo.home` 策略範例不是正式授權設定。
- 目前不公布方案價格，也不開放付費認證報名。見 [COMMERCIAL.md](COMMERCIAL.md)。

已知限制見 [Core §27](specification/AMO-Core.md#27-known-limitations-of-v02-public-preview) 與 [CHANGELOG.md](CHANGELOG.md)。

### 參與方式

規範變更應先說明問題與相容性，再透過[治理流程](GOVERNANCE.md#rfc-process)提交 RFC。Schema、範例與測試必須同步更新。安全問題依 [SECURITY.md](SECURITY.md) 回報。

規範文件採用 CC BY 4.0；Schema、程式碼、測試與範例採用 Apache License 2.0，兩者均允許商業使用。AMO 名稱、Logo 與認證標識適用獨立的 [TRADEMARK.md](TRADEMARK.md)，商業服務邊界見 [COMMERCIAL.md](COMMERCIAL.md)。

專案維護 Skill 位於 `.agents/skills/amo-project-maintainer/`，會在改動前檢查內部/公開隔離、版本邊界、結構、語言政策與測試。
