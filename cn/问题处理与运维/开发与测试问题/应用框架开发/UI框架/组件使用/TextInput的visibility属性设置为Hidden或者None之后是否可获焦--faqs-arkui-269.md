---
title: "TextInput的visibility属性设置为Hidden或者None之后是否可获焦"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-269
fileName: faqs-arkui-269
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:39"
---
# TextInput的visibility属性设置为Hidden或者None之后是否可获焦

设置visibility属性为Hidden后，仍占据布局空间但组件会从页面中消失，因此无法获得焦点。可以通过将textInput的opacity属性设置为0来隐藏组件，不改变布局特性的同时不影响焦点的获取。
