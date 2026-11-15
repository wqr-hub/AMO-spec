# 贡献指南

AMO 采用规范、Schema、示例和测试共同演进的方式。提交变更前，请先确认它属于勘误、兼容性扩展还是破坏性变更。

## 开始之前

1. 阅读 [AMO Core](specification/AMO-Core.md)、[实施基线](specification/implementation-baseline.zh-CN.md)和[治理规则](GOVERNANCE.md)。
2. 在 Issue 中描述问题、受影响条款、预期行为和兼容性影响。
3. 改变 Core 结构、Action 语义、版本规则、安全边界或扩展机制时，先在 `proposals/` 提交 RFC 草案。

## 变更要求

- 规范正文的规范性条款使用 `MUST`、`SHOULD`、`MAY`，并遵循 Core §3 的语义。
- 新增必填字段、改变既有字段含义或重命名标识符属于不兼容变更，需要 MAJOR 版本评审。
- Schema 默认保留未知字段。不要通过宽泛的禁令破坏前向兼容性，除非该行为已由规范明确要求。
- 每个新增对象、Action 或扩展示例都必须有对应的有效或无效测试。
- 标识符、类型和能力必须使用稳定命名空间，并同步更新 `registries/`。
- 文档、Schema、注册表、示例和测试应在同一 PR 中保持一致。

## 本地检查

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

提交前至少运行：

```sh
python tools/validator/validate.py --kind bundle examples/home/household.json
python tools/validator/validate.py --kind action examples/home/adjust-inventory.action.json
python -m unittest discover -s tests -v
python .agents/skills/amo-project-maintainer/scripts/check_public_repo.py
```

## 文档约定

- 文件使用 UTF-8，默认使用 LF 换行。
- 中文正文优先使用简洁、可验证的规范语言。
- 示例时间使用带时区的 RFC 3339 时间戳。
- 不要提交真实家庭数据、Token、私密媒体链接或未经授权的标识符。
- 链接到规范时使用 `specification/AMO-Core.md` 的稳定路径。
- 本地绝对路径、用户名、未定价格和内部客户信息不得进入公开文档。

## 公开与内部材料

`internal/` 是本地初创规划区，已通过 `.gitignore` 排除，不进入提交或公开仓库。未定价格、收入假设、内部路线、客户研究和未采纳方案默认放在这里。

内部内容转为公开前，必须获得明确采纳决定，并移除未公开定价、预算、客户、合作伙伴、凭据和无法验证的市场判断。公开文档不得链接 `internal/`。

## RFC 生命周期

RFC 依次经过草案、社区评审、维护者评审、接受或拒绝、实施和发布。状态与决策记录在对应提案中；重大分歧不能由代码合并代替公开讨论。

## 许可与来源

提交内容必须由贡献者有权提交。默认按组件授权：

- `specification/` 与治理文档：CC BY 4.0。
- Schema、代码、测试与可执行示例：Apache License 2.0。
- AMO 名称、Logo 与认证标识：不随许可授权，适用 [TRADEMARK.md](TRADEMARK.md)。

完整映射见 [LICENSE](LICENSE)。正式贡献协议或 DCO 要求公布前，维护者应在合并记录中明确许可假设。
