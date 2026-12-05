---
title: "如何定义一个未知类型的对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-141
fileName: faqs-arkts-141
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:43"
---
# 如何定义一个未知类型的对象

可使用Record类型，有几个属性就对应几个类型参数，参考代码如下：

```
const asd: Record<string, number | string> = {
  'name': 'xc',
  'age': 29
}
```
