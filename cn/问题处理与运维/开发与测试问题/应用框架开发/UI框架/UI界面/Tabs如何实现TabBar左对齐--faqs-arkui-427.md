---
title: "Tabs如何实现TabBar左对齐"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-427
fileName: faqs-arkui-427
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# Tabs如何实现TabBar左对齐

通过[TabsOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#tabsoptions15)的barModifier属性设置TabBar的[align](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-location#align)参数，可以实现页签对齐布局效果。类似于文本对齐，开发者可以自行设置居中、居上、居下、居左或者居右对齐，在RTL布局下建议使用start/end替代left/right。具体可参考示例代码：[示例16（页签对齐布局）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#示例16页签对齐布局)。
