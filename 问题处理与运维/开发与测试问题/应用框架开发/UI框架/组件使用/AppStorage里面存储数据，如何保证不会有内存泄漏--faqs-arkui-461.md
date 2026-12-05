---
title: "AppStorage里面存储数据，如何保证不会有内存泄漏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-461
fileName: faqs-arkui-461
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# AppStorage里面存储数据，如何保证不会有内存泄漏

**问题描述**

在entryability里用AppStorage存储数据，'当需要访问数据时进行读取会存在内存泄漏吗？

**解决措施**

AppStorage是在应用启动时创建的单例，用于提供应用状态数据的中心存储，这些状态数据在应用级别可访问。AppStorage在应用运行过程中保留其属性，开发者自行管理AppStorage里面的变量生命周期，如不使用可以通过[delete接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management#delete10)删掉。
