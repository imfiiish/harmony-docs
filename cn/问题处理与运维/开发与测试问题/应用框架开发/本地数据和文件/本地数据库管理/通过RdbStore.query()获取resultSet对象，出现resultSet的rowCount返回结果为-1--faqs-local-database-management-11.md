---
title: "通过RdbStore.query()获取resultSet对象，出现resultSet的rowCount返回结果为-1"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-11
fileName: faqs-local-database-management-11
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:12"
---
# 通过RdbStore.query()获取resultSet对象，出现resultSet的rowCount返回结果为-1

查询失败，返回结果为-1。

以下是一种可能的情况：

如果RdbPredicates对象传入错误的表名，调用query接口后，返回的ResultSet对象不会为空，也不会立即抛出异常。但在对ResultSet对象进行操作时，会触发异常。

ROWCOUNT == 0：表中无数据。

ROWCOUNT == -1：表示没有表。
