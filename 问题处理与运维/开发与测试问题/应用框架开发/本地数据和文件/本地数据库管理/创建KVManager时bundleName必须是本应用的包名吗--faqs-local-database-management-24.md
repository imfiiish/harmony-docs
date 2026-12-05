---
title: "创建KVManager时bundleName必须是本应用的包名吗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-24
fileName: faqs-local-database-management-24
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:17"
---
# 创建KVManager时bundleName必须是本应用的包名吗

虽然bundleName可以使用非本应用包名，但由于closeKVStore/deleteKVStore等操作需要验证appId与bundleName的一致性，为避免混淆建议使用应用包名。
