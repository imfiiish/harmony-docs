---
title: "NavDestinationMode.DIALOG模式下，如何针对弹窗内容或者背景遮罩做转场动效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-417
fileName: faqs-arkui-417
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# NavDestinationMode.DIALOG模式下，如何针对弹窗内容或者背景遮罩做转场动效

**问题背景**

开发者对默认dialog动画不满意或需自定义转场动画。

**解决措施**

- 如对默认dialog动画不满意，开发者可以为NavDestination页面设置systemTransition属性为SLIDE_RIGHT（从右侧划入）、SLIDE_BOTTOM（从底部划入）等转场效果。
- 如需自定义动画可以为NavDestination页面设置customTransition属性。

**参考链接**

[示例2（设置NavDestination自定义转场）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination#示例2设置navdestination自定义转场)

[示例3（设置指定的NavDestination系统转场）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination#示例3设置指定的navdestination系统转场)
