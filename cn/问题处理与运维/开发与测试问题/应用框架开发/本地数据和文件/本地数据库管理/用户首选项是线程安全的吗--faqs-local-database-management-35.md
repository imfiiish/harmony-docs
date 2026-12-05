---
title: "用户首选项是线程安全的吗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-35
fileName: faqs-local-database-management-35
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:19"
---
# 用户首选项是线程安全的吗

首选项是线程安全的，支持多线程访问并确保数据一致性，但仅限同进程内使用，不支持多进程场景。
