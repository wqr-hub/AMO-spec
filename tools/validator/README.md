# AMO Validator

预览 Validator 提供：

- 严格 JSON 读取：拒绝重复键和非有限数常量。
- Core Object、Action Request 和 Action Result Schema 校验。
- 带时区 RFC 3339 时间格式检查。
- Home Family/Location 关系基数、空间环、跨家庭位置和投影检查。
- Home Action 的最小版本、幂等键和输入检查。
- 请求与成功结果的目标、版本推进和事件关联检查。
- Memory、Event、Evidence、Asset、Region、Embedding、Observation 和 Query 的 Draft 记录检查。
- Memory 确认条件、Event 时间/版本顺序、Region 坐标边界、Observation Region 身份和 Query 完整性语义。

## 命令

```sh
python tools/validator/validate.py --kind object examples/core/object.json
python tools/validator/validate.py --kind bundle examples/home/household.json
python tools/validator/validate.py --kind action examples/agent/action-request.json
python tools/validator/validate.py --kind result \
  --request examples/home/adjust-inventory.action.json \
  examples/home/adjust-inventory.result.json
python tools/validator/validate.py --kind memory examples/home/memory-record.json
python tools/validator/validate.py --kind query-result examples/home/query-result.json
python tools/validator/validate.py --kind observation examples/home/observation.json
```

`--allow-unresolved` 只适用于 bundle，允许外部关系目标尚未载入。该模式会打印警告，因为图完整性和写入安全尚未建立。

## 边界

Validator 不执行 Policy 条件、审批验证、幂等存储、事务、并发或迁移。它通过 Schema 不能证明 Level 1/2/3 一致性，也不能证明 Action、Query 或 Observation 已获授权。
