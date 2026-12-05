---
title: "Extension类进程崩溃是否会导致主进程崩溃"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/ability-kit-faq-0015
fileName: ability-kit-faq-0015
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability） > 常见问题"
updated: "2026-10-27 03:22:09"
---
# Extension类进程崩溃是否会导致主进程崩溃

**Q：Extension类进程崩溃是否会导致主进程崩溃？**

**A**：子进程的崩溃不会直接导致主进程崩溃。只有当子进程的崩溃导致主进程在使用部分功能时抛出了未被应用捕获的异常，才会间接导致主进程崩溃。
