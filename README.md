# AMO Standard

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

## English

AMO (AI Managed Object) is a common object language for AI systems and Agents. The project follows **Open Standard, Open Ecosystem**: Core is free for personal, team, and commercial use, while commercial value comes from enterprise tools, official certification, hosting, and technical services.

AMO is an object-expression layer for AI facing the real world. An AI system should not understand a household item, vehicle, machine, document, or task only as an isolated record in one application; it should understand the object's identity, current state, relations, evidence, memory, capabilities, permissions, and possible actions through a shared semantic model.

AMO is not a database schema, a UI protocol, a model vendor API, or a replacement for every application model. It is a durable language between applications and Agents: applications remain independent, models remain replaceable, and the object meaning remains legible across systems.

### Why AMO

- **The real object comes before the screen.** Model stable identity and world state, not only cards, pages, or local database rows.
- **Meaning comes before storage.** Separate semantic contracts from the database, backend, model, and transport that happen to implement them.
- **Evidence comes before belief.** Keep observation, model inference, user confirmation, and committed state distinguishable.
- **Permission comes before action.** Capability describes what can be done; Policy, Scope, and Approval decide whether it may happen.
- **Open extension comes before monoculture.** Keep Core small and stable while domains add their own objects, relations, capabilities, and Profiles.

> Status: `AMO Core V0.2.1` Public Preview. The specification, schemas, and tests support early implementation and review, but the project has not released a formal certification suite and no application is represented as conformant.

### Start Here

- [AMO Core Specification](specification/AMO-Core.md): canonical Core text.
- [Implementation Baseline](specification/implementation-baseline.md): supplemental V0.2.1 behavior requirements.
- [Home Extension](extensions/home/README.md): minimal `amo.home 0.1.0` extension.
- [Homiuno](extensions/home/README.md#reference-implementation-example-homiuno): a Home reference implementation candidate, not a certified implementation.
- [Home Profiles Draft](extensions/home/profiles/README.md): proposed `0.2.0` Memory, Query, Observation, and Reminder Profiles.
- [Agent Contract](specification/AMO-Agent.md): Draft Connection, Grant, Tool, Provider, and Skill boundaries.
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
- Memory, Query, Observation, and Reminder Profiles adopted from reference-implementation feedback are Draft and do not raise `amo.home` from `0.1.0`.
- JSON schemas preserve unknown fields and extensions, but readable data is not executable data.
- The `amo.home` policy examples are not production authorization configurations.
- The project does not currently publish plan prices or open paid certification enrollment. See [COMMERCIAL.md](COMMERCIAL.md).

Known limitations are recorded in [Core §27](specification/AMO-Core.md#27-known-limitations-of-v02-public-preview) and [CHANGELOG.md](CHANGELOG.md).

### Participation

Report specification and interoperability problems through [GitHub Issues](https://github.com/wqr-hub/AMO-spec/issues/new/choose). Use [GitHub Discussions](https://github.com/wqr-hub/AMO-spec/discussions) for questions and early ideas. Open a direct PR for non-normative fixes, and use the [RFC process](GOVERNANCE.md#rfc-process) for new normative rules or incompatible changes. Report security and privacy issues privately according to [SECURITY.md](SECURITY.md).

Specification documents use CC BY 4.0; schemas, code, tests, and examples use Apache License 2.0. Both permit commercial use. AMO names, logos, and certification marks follow the separate [TRADEMARK.md](TRADEMARK.md). Commercial service boundaries are in [COMMERCIAL.md](COMMERCIAL.md).

## 简体中文

AMO（AI Managed Object，AI 管理对象）是面向 AI 系统与 Agent 的通用对象语言。项目采用 **Open Standard, Open Ecosystem（开放标准、开放生态）**：Core 可免费用于个人、团队和商业产品，商业价值来自企业工具、官方认证、托管服务和技术支持。

AMO 是 AI 面向现实世界的对象表达层。AI 不应只把家庭物品、车辆、机器、文档或任务理解为某个应用中的孤立记录，而应通过共享语义模型理解对象的身份、当前状态、关系、证据、记忆、能力、权限和可执行操作。

AMO 不是数据库 Schema、界面协议、某个模型厂商的 API，也不是要取代所有应用模型。它更像应用与 Agent 之间的长期语言：应用保持独立，模型可以替换，而对象含义能够跨系统被理解。

### 为什么需要 AMO

- **现实对象先于界面。** 表达稳定身份与现实世界状态，而不只是卡片、页面或本地数据库行。
- **语义先于存储。** 将语义契约与具体数据库、后端、模型和传输方式分开。
- **证据先于信念。** 观察、模型推断、用户确认与已提交状态必须保持可区分。
- **授权先于操作。** Capability 描述“能做什么”，Policy、Scope 和 Approval 决定“是否允许做”。
- **开放扩展先于单一实现。** Core 保持小而稳定，由领域扩展对象、关系、能力和 Profile。

> 状态：`AMO Core V0.2.1` 公开预览版。规范、Schema 和测试可用于早期实现与评审，但项目尚未发布正式认证套件，也不表示任何应用已经通过一致性验收。

### 从这里开始

- [AMO Core 规范](specification/AMO-Core.md)：Core 正文的唯一维护版本。
- [实施基线](specification/implementation-baseline.md)：V0.2.1 补充行为要求。
- [Home 扩展](extensions/home/README.md)：最小 `amo.home 0.1.0` 扩展。
- [Homiuno（中国大陆：家里有AI）](extensions/home/README.md#reference-implementation-example-homiuno)：Home 参考实现候选，未获认证。
- [Home Profiles 草案](extensions/home/profiles/README.md)：提议中的 `0.2.0` Memory、Query、Observation 和 Reminder Profile。
- [Agent 合约](specification/AMO-Agent.md)：Draft Connection、Grant、Tool、Provider 和 Skill 边界。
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
/tmp/amo-v02-venv/bin/python tools/check_public_repo.py
```

`tools/validate.py` 保留为兼容入口。静态校验只覆盖结构、版本、关系和有限 Home 语义；授权、并发、事务、幂等恢复和迁移保真仍由实现方负责。

### 当前边界

- `.amo` Package、Agent 传输、同步算法、正式认证和完整独立记录 Schema 尚未定稿。
- 从参考实现反馈采纳的 Memory、Query、Observation 和 Reminder Profiles 仍为 Draft，未将 `amo.home` 从 `0.1.0` 升级。
- JSON Schema 会保留未知字段和扩展，但“可读取”不等于“可执行”。
- `amo.home` 策略示例不是生产授权配置。
- 当前不公布套餐价格，也不开放付费认证报名。见 [COMMERCIAL.md](COMMERCIAL.md)。

已知限制见 [Core §27](specification/AMO-Core.md#27-known-limitations-of-v02-public-preview) 和 [CHANGELOG.md](CHANGELOG.md)。

### 参与方式

规范和互操作问题请提交 [GitHub Issue](https://github.com/wqr-hub/AMO-spec/issues/new/choose)。[GitHub Discussions](https://github.com/wqr-hub/AMO-spec/discussions) 可用于问答和早期建议。不改变规范语义的修正可直接提交 PR；新增规范要求或不兼容变更走 [RFC 流程](GOVERNANCE.md#rfc-process)。安全和隐私问题按 [SECURITY.md](SECURITY.md) 私下报告。

规范文档采用 CC BY 4.0；Schema、代码、测试和示例采用 Apache License 2.0，两者均允许商业使用。AMO 名称、Logo 和认证标识适用独立的 [TRADEMARK.md](TRADEMARK.md)，商业服务边界见 [COMMERCIAL.md](COMMERCIAL.md)。

## 繁體中文

AMO（AI Managed Object，AI 管理物件）是面向 AI 系統與 Agent 的通用物件語言。專案採用 **Open Standard, Open Ecosystem（開放標準、開放生態）**：Core 可免費用於個人、團隊與商業產品，商業價值來自企業工具、官方認證、託管服務與技術支援。

AMO 是 AI 面向現實世界的物件表達層。AI 不應只把家庭物品、車輛、機器、文件或任務理解為某個應用中的孤立紀錄，而應透過共享語意模型理解物件的身份、目前狀態、關係、證據、記憶、能力、權限與可執行操作。

AMO 不是資料庫 Schema、介面協定、某個模型供應商的 API，也不是要取代所有應用模型。它更像應用與 Agent 之間的長期語言：應用保持獨立，模型可以替換，而物件含義能夠跨系統被理解。

### 為什麼需要 AMO

- **現實物件先於介面。** 表達穩定身份與現實世界狀態，而不只是卡片、頁面或本地資料庫列。
- **語意先於儲存。** 將語意契約與具體資料庫、後端、模型和傳輸方式分開。
- **證據先於信念。** 觀察、模型推斷、使用者確認與已提交狀態必須保持可區分。
- **授權先於操作。** Capability 描述「能做什麼」，Policy、Scope 與 Approval 決定「是否允許做」。
- **開放擴充先於單一實作。** Core 保持小而穩定，由領域擴充物件、關係、能力與 Profile。

> 狀態：`AMO Core V0.2.1` 公開預覽版。規範、Schema 與測試可用於早期實作與審查，但專案尚未發布正式認證套件，也不表示任何應用已通過一致性驗收。

### 從這裡開始

- [AMO Core 規範](specification/AMO-Core.md)：Core 正文的唯一維護版本。
- [實作基線](specification/implementation-baseline.md)：V0.2.1 補充行為要求。
- [Home 擴充](extensions/home/README.md)：最小 `amo.home 0.1.0` 擴充。
- [Homiuno（中國大陸：家里有AI）](extensions/home/README.md#reference-implementation-example-homiuno)：Home 參考實作候選，未獲認證。
- [Home Profiles 草案](extensions/home/profiles/README.md)：提議中的 `0.2.0` Memory、Query、Observation 與 Reminder Profile。
- [Agent 合約](specification/AMO-Agent.md)：Draft Connection、Grant、Tool、Provider 與 Skill 邊界。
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
- 從參考實作回饋採納的 Memory、Query、Observation 與 Reminder Profiles 仍為 Draft，未將 `amo.home` 從 `0.1.0` 升級。
- JSON Schema 會保留未知欄位與擴充，但「可讀取」不等於「可執行」。
- `amo.home` 策略範例不是正式授權設定。
- 目前不公布方案價格，也不開放付費認證報名。見 [COMMERCIAL.md](COMMERCIAL.md)。

已知限制見 [Core §27](specification/AMO-Core.md#27-known-limitations-of-v02-public-preview) 與 [CHANGELOG.md](CHANGELOG.md)。

### 參與方式

規範與互通性問題請提交 [GitHub Issue](https://github.com/wqr-hub/AMO-spec/issues/new/choose)。[GitHub Discussions](https://github.com/wqr-hub/AMO-spec/discussions) 可用於問答和早期建議。不改變規範語意的修正可直接提交 PR；新增規範要求或不相容變更走 [RFC 流程](GOVERNANCE.md#rfc-process)。安全與隱私問題依 [SECURITY.md](SECURITY.md) 私下回報。

規範文件採用 CC BY 4.0；Schema、程式碼、測試與範例採用 Apache License 2.0，兩者均允許商業使用。AMO 名稱、Logo 與認證標識適用獨立的 [TRADEMARK.md](TRADEMARK.md)，商業服務邊界見 [COMMERCIAL.md](COMMERCIAL.md)。
