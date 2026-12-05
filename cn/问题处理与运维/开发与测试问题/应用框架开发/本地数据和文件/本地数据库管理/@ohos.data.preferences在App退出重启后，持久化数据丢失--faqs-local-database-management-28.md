---
title: "@ohos.data.preferences在App退出重启后，持久化数据丢失"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-28
fileName: faqs-local-database-management-28
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:18"
---
# @ohos.data.preferences在App退出重启后，持久化数据丢失

数据持久化需要在调用preferences.put(key, value)后调用preferences.flush()接口以实现数据持久化。若不调用flush()，数据可能仅保存在内存中而不会写入持久化存储，导致应用退出后数据丢失。

**参考链接**

[通过用户首选项实现数据持久化 (ArkTS)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/data-persistence-by-preferences)
