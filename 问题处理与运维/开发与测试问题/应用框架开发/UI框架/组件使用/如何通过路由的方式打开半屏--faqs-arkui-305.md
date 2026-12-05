---
title: "如何通过路由的方式打开半屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-305
fileName: faqs-arkui-305
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:40"
---
# 如何通过路由的方式打开半屏

统一使用导航组件（Navigation）进行操作，组件导航中参考页面显示类型的弹窗类型为 NavDestinationMode.DIALOG，DIALOG默认透明，进出路由栈不影响下层NavDestination的生命周期。

**参考链接**

[页面显示类型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-navdestination#页面显示类型)
