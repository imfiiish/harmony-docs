---
title: "ArkTS是否支持匿名内部类"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-97
fileName: faqs-arkts-97
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:34"
---
# ArkTS是否支持匿名内部类

ArkTS不支持匿名类，建议使用嵌套类实现。

因为使用匿名类创建的对象类型未知，这与ArkTS[不支持structural typing](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/typescript-to-arkts-migration-guide#不支持structural-typing)和对象字面量的类型冲突。限制主要是考虑运行时的性能开销，需要显式声明类。

**参考链接**

[不支持使用类表达式](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/typescript-to-arkts-migration-guide#不支持使用类表达式)
