---
title: "插入数据之后，RDB数据库的wal文件体积异常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-34
fileName: faqs-local-database-management-34
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:18"
---
# 插入数据之后，RDB数据库的wal文件体积异常

**解决措施**

在开启读事务或结果集未关闭的情况下持续执行增删改操作，会导致WAL文件大小超过默认上限，此时系统会抛出错误码14800047。

处理该错误码时，检查结果集或事务状态。
