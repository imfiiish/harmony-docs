---
title: "数据库batchInsert和单个事务insert效率问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-18
fileName: faqs-local-database-management-18
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:15"
---
# 数据库batchInsert和单个事务insert效率问题

事务插入无法达到批量插入的效率。在插入100条记录时，单独事务插入需要执行100次数据库操作，而批量插入只需一次批量操作。批量插入接口在单次操作中完成数据写入，其内部已包含事务处理机制。
