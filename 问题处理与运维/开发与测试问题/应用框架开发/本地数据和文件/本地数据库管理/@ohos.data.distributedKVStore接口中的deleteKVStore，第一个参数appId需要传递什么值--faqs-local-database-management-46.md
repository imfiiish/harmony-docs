---
title: "@ohos.data.distributedKVStore接口中的deleteKVStore，第一个参数appId需要传递什么值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-46
fileName: faqs-local-database-management-46
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-11-19 01:48:39"
---
# @ohos.data.distributedKVStore接口中的deleteKVStore，第一个参数appId需要传递什么值

在 @ohos.data.distributedKVStore 接口中的[deleteKVStore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributedkvstore#deletekvstore)方法中，第一个参数 appId 需要传递的是应用的BundleName。

[BundleName](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/app-configuration-file#配置文件标签)为应用的Bundle名称，用于标识应用的唯一性，在工程 AppScope/app.json5 配置文件的 bundleName 标签中声明。
