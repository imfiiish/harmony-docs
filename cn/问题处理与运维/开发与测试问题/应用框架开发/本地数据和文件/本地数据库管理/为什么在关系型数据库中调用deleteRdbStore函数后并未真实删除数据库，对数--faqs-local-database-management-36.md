---
title: "为什么在关系型数据库中调用deleteRdbStore函数后并未真实删除数据库，对数据库的操作依旧可用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-36
fileName: faqs-local-database-management-36
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:19"
---
# 为什么在关系型数据库中调用deleteRdbStore函数后并未真实删除数据库，对数据库的操作依旧可用

建立数据库时，如果在 StoreConfig 中配置了自定义路径，调用 relationalStore.deleteRdbStore 接口删除数据库将无效，必须使用[deleteRdbStore10+](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-data-relationalstore-f#relationalstoredeleterdbstore10)接口。数据库删除成功后，建议将数据库对象置为null以避免内存泄漏。

**参考链接**

[关系型数据库](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-data-relationalstore)
