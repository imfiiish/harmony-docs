---
title: "弹窗组件无法进入onPageShow方法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-59
fileName: faqs-arkui-59
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:17"
---
# 弹窗组件无法进入onPageShow方法

自定义弹窗作为自定义组件的一种，拥有自定义组件生命周期aboutToAppear和aboutToDisappear。

onPageShow和onPageHide仅作为页面生命周期提供，@Entry修饰的自定义组件定义为页面，不适用于自定义弹窗。

**参考链接**

[自定义组件生命周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-page-custom-components-lifecycle)
