---
title: "console.log与hilog区别及使用选择常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0001
fileName: performance-analysis-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维 > 常见问题"
updated: "2026-10-27 03:20:11"
---
# console.log与hilog区别及使用选择常见问题

**Q：console.log和hilog的区别是什么，如何选择使用？**

A：console.log和hilog的区别及使用选择说明如下：

- console.log是对hilog日志系统的封装，采用默认参数。日志业务领域为A0c0d0，日志TAG为JSApp，日志级别为info。
- hilog日志打印时包含四部分：日志业务领域、日志TAG、日志级别和日志内容。开发者可以自定义设置日志业务领域、日志TAG和日志级别。
- console主要用于应用开发的调试阶段。
- 推荐使用hilog对日志系统进行分类和统一处理。使用console.log打印日志，不方便日志定位。

参考链接：[Hilog](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hilog)。
