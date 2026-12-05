---
title: "Navigation页面级弹窗，下层页面如何监听是否被Dialog覆盖"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-402
fileName: faqs-arkui-402
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# Navigation页面级弹窗，下层页面如何监听是否被Dialog覆盖

可以通过[Class (UIObserver)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver)监听[NavDestination](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination)组件的生命周期。生命周期可以参考下方文档。从API17开始，新增onActive、onInactive生命周期，在Dialog弹出、销毁时会分别触发下层页面的onInactive、onActive生命周期。

**参考链接**

[页面生命周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-navdestination#页面生命周期)
