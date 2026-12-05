---
title: "struct和class的区别是什么"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-284
fileName: faqs-arkui-284
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# struct和class的区别是什么

在ArkUI框架中，struct只在自定义组件中使用，@Component装饰的struct构成的自定义组件实例，与class生成的实例具有不同的类型特性。如果开发者需要使用组件作为参数在组件之间传递，可以使用[自定义占位节点](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-user-defined-place-holder)。
