---
title: "Navigation管理的页面生命周期是什么，需要什么回调监听页面生命周期"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-403
fileName: faqs-arkui-403
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# Navigation管理的页面生命周期是什么，需要什么回调监听页面生命周期

Navigation组件作为路由容器的实现，其生命周期承载在[NavDestination](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination)组件上，以组件事件的形式开放。Navigation管理的页面生命周期包括onAppear（通用生命周期事件）、onShown（NavDestination组件布局显示之后执行）、onActive（NavDestination处于激活态触发）等等，具体可参考下方文档。可以通过[Class (UIObserver)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver)监听NavDestination组件的生命周期。

**参考链接**

[组件导航(Navigation) (推荐)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-navigation)

[页面生命周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-navdestination#页面生命周期)
