---
title: "首选项错误码：code:'401' err: Error: Parameter error. The type of 'value' must be ValueType. 如何排查问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-31
fileName: faqs-local-database-management-31
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:18"
---
# 首选项错误码：code:"401" err: Error: Parameter error. The type of 'value' must be ValueType. 如何排查问题

优先排查value长度。如果value值为字符串类型，请使用UTF-8编码格式。value值可以为空，不为空时长度不超过8192个字节。

Parameter error问题的原因包括：参数值超出有效范围、参数类型不匹配、必填参数缺失等。

- Mandatory parameters are not specified：未指定强制参数，未传入指定参数。
- 参数类型不正确：参数类型不匹配，需要检查并确保参数类型正确。
- 参数验证失败：参数无效或超出指定范围。
