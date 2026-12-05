---
title: "Navigation页面接收参数一般推荐在什么生命周期接收"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-419
fileName: faqs-arkui-419
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# Navigation页面接收参数一般推荐在什么生命周期接收

- 页面新创建时，推荐在NavDestination的onReady生命周期中处理参数。
- API18及以下版本，单实例跳转场景需要开发者自行管理参数。
- 当同时实现onReady和onNewParam时，API version 19及以上版本会优先触发onNewParam回调。
