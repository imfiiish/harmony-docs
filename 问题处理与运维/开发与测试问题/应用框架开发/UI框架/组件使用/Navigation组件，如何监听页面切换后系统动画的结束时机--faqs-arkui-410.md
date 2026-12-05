---
title: "Navigation组件，如何监听页面切换后系统动画的结束时机"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-410
fileName: faqs-arkui-410
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:33"
---
# Navigation组件，如何监听页面切换后系统动画的结束时机

**问题描述**

业务需要在Navigation的pop动画结束时进行操作，Navigation是否有对应的动画结束时机。

**解决措施**

Navigation进行pop操作时，退场页面会在动画结束时执行onDisappear生命周期，开发者可以在onDisappear()中进行逻辑处理。

**参考链接**

[页面生命周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-navdestination#页面生命周期)
