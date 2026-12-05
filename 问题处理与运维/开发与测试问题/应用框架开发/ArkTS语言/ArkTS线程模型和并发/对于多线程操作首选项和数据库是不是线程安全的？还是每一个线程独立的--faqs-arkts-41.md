---
title: "对于多线程操作首选项和数据库是不是线程安全的？还是每一个线程独立的"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-41
fileName: faqs-arkts-41
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:29"
---
# 对于多线程操作首选项和数据库是不是线程安全的？还是每一个线程独立的

该方法是线程安全的。

- 首选项默认支持线程安全，允许多个线程同时读取数据。为了防止数据不一致，写入操作必须进行同步控制。
- 数据库SQLite和ORM框架均为线程安全。需要合理管理连接和操作。
