---
title: "Reader Kit中PageDataInfo的startDomPos或endDomPos值的含义是什么"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-reader-2
fileName: faqs-reader-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 电子书阅读服务（Reader Kit）"
updated: "2026-10-27 03:02:20"
---
# Reader Kit中PageDataInfo的startDomPos或endDomPos值的含义是什么

#### 问题现象

获取到PageDataInfo中的startDomPos，其中数字及符号的含义是什么？

#### 解决方案

domPos可以简单理解为某个元素在DOM树中的位置，也就是根节点如何到该元素的路径。

完整的domPos格式如下：

章节标识=子节点索引=子孙节点索引#文字索引;@;进度。
