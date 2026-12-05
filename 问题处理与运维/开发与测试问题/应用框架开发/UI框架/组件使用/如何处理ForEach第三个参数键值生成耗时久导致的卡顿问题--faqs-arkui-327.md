---
title: "如何处理ForEach第三个参数键值生成耗时久导致的卡顿问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-327
fileName: faqs-arkui-327
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# 如何处理ForEach第三个参数键值生成耗时久导致的卡顿问题

针对ForEach耗时影响性能，需要注意[键值生成规则](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-rendering-control-foreach#键值生成规则)即KeyGenerator函数。

使用ForEach渲染时，第三个参数KeyGenerator函数如果缺省，ArkUI框架会使用默认的键值生成函数，即(item: any, index: number) => index + '_' + JSON.stringify(item)。在处理复杂对象集合和复杂交互时，这会影响渲染性能。为确保键值的唯一性，建议使用对象数据中的唯一id作为键值，避免在KeyGenerator函数中使用数据项索引index。
