## 变更摘要

请说明修改的规范条款、行为或仓库结构。

## 兼容性

- [ ] 无规范性变化
- [ ] 向后兼容的新增
- [ ] 不兼容变更，已关联 RFC
- [ ] Schema / 示例 / 注册表已同步

## 验证

```sh
python tools/validator/validate.py --kind bundle examples/home/household.json
python -m unittest discover -s tests -v
```

如未运行某项检查，请说明原因。

## 安全与数据

- [ ] 未包含真实家庭数据、凭据或未授权的私密链接
- [ ] 未知字段、未知扩展和未解析引用的影响已说明
