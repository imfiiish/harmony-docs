---
title: "如何判断JS对象中是否存在某个值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-192
fileName: faqs-arkui-192
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:34"
---
# 如何判断JS对象中是否存在某个值

Object.values(对象名).indexOf(待检测值)，若返回-1表示不包含对应值；返回值不等于-1则表示包含。

```
var res = array.indexOf(val)
```
