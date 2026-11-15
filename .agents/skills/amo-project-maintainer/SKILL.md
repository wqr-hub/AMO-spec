---
name: amo-project-maintainer
description: Maintain the public AMO standard repository while keeping local internal planning out of Git. Use when editing AMO specifications, schemas, examples, tests, commercial or licensing documents, repository structure, or validation workflows.
---

# AMO Project Maintainer

AMO 是公开标准仓库。所有会进入 Git 的内容都必须按可公开发布、可审查、可验证的标准编写。

## 内容边界

- `internal/` 是本地初创规划区，已在 `.gitignore` 中排除。不得把内部材料、链接、路径或结论直接提交到公开内容。
- 内部内容转入公开前，必须有明确采纳决定，并移除未定价格、预算、客户、合作伙伴、内部争论、凭据和无法验证的市场判断。
- 不确定是否适合公开时，先放在 `internal/`；不要先放进公开文档再等待清理。
- README 的“仓库结构”是公开顶层目录契约。新增未列出的文档或目录前，必须先判断是否应进入 `internal/`；确实需要公开时同步更新 README 结构。

公开文档只允许：

- 已采纳的原则、规则和架构。
- 已发布或明确标记 Draft 的 Schema、Profile、RFC 与测试。
- 可验证的许可、商标、认证和兼容性表述。
- 不构成报价的服务层次和商业原则。具体价格、折扣和收入目标留在 `internal/`。

## 开工检查

1. 运行 `git status --short --branch`。
2. 确认 `internal/` 出现在 `.gitignore`。
3. 判断请求是在修改公开仓库、内部规划，还是把内部材料提升为公开内容。
4. 找到唯一规范来源，并检查相关 Schema、示例、注册表、测试和版本声明。
5. 不要因为文档目录存在就推断功能已经发布。Draft、Planned 和 Public Preview 必须保持区分。

## 编辑规则

### 规范与版本

- `AMO-Core.md` 是唯一边界的 Core 正文；专题文档不得静默放宽强制条款。
- Core、`amo.home`、Profile、Schema、Package、应用和实现版本是不同版本轴。
- 除非有明确发布决定，不提升 manifest、Schema 或 `tested_core_versions`。
- 新增 Memory、Query、Observation 等能力时，先判断应归 Core Records、Home Profile、Agent、Package、Sync 还是 Security。

### 公开文档

- 每个顶层领域保留一个主索引，不新增仅含 Planned 或二次跳转的 README。
- 项目报告进入 `internal/migration/home-app/`，历史报告进入内部 `analysis/`，公开仓库不建立迁移目录。
- 旧路径重定向、历史复核、候选清单和其他非结构文档不保留在公开根目录。
- 规范使用中文可审查表述，`MUST`、`SHOULD`、`MAY` 保持规范性。
- 链接必须指向实际文件；不要链接 `internal/`。
- 商业公开文档可以说明免费层、服务层和认证原则，但不能泄露未定价格。
- 许可必须按组件区分：文档 CC BY 4.0，Schema、代码、测试与示例 Apache-2.0，商标独立。

### 安全与数据

- 不提交真实家庭数据、客户数据、Token、密钥、私密媒体或未授权标识符。
- 导入对象、扩展、Memory、Evidence 和资源都按不可信数据处理。
- Schema 通过不等于授权、事务、幂等或安全认证。
- 认证不能购买通过结论；商业合作不能改变技术要求。

## 验证

优先运行：

```sh
python tools/validator/validate.py --kind bundle examples/home/household.json
python tools/validator/validate.py --kind memory examples/home/memory-record.json
python tools/validator/validate.py --kind query-result examples/home/query-result.json
python -m unittest discover -s tests -v
```

结束前运行技能安全脚本：

```sh
python .agents/skills/amo-project-maintainer/scripts/check_public_repo.py
```

脚本检查 `internal/` 忽略状态、已跟踪路径、公开 Markdown 的 `internal/` 链接以及明显的未定价格标记。它是保护检查，不替代代码测试和人工公开审查。

## 完成条件

- 公开内容不包含内部规划、未定报价、凭据或未披露个人信息。
- 相关规范、Schema、示例、测试、索引和 CHANGELOG 已同步。
- 没有新增空占位目录或无意义索引。
- 版本声明与实际状态一致。
- 测试和安全脚本通过，或明确说明未验证原因。
