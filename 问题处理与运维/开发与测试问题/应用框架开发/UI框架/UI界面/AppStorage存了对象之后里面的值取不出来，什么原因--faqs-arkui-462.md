---
title: "AppStorage存了对象之后里面的值取不出来，什么原因"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-462
fileName: faqs-arkui-462
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# AppStorage存了对象之后里面的值取不出来，什么原因

**问题描述**

AppStorage存的数据取不出来，存储包含字符串数组的对象时会出现异常。

**解决措施**

AppStorage结合PersistentStorage实现持久化存储UI状态时，可以存储字符串数据，但不支持嵌套对象（对象数组，对象的属性是对象等）。因为目前框架无法检测AppStorage中嵌套对象（包括数组）值的变化，所以无法写回到PersistentStorage中。

**参考链接**

[PersistentStorage：持久化存储UI状态](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-persiststorage#限制条件)
