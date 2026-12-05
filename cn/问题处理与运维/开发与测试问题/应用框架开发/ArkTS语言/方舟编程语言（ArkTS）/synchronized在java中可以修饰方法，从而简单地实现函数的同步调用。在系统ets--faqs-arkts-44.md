---
title: "synchronized在java中可以修饰方法，从而简单地实现函数的同步调用。在系统ets开发中，如何简单实现该功能"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-44
fileName: faqs-arkts-44
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:28"
---
# synchronized在java中可以修饰方法，从而简单地实现函数的同步调用。在系统ets开发中，如何简单实现该功能

支持[AsyncLock](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-arkts-utils-locks#asynclock)形式的同步机制，将需要同步的代码块放到异步代码块中。
