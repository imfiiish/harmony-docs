---
title: "Navigation路由，下层页面通过什么周期方法感知上层NavDestinationMode.DIALOG的弹出以及销毁"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-407
fileName: faqs-arkui-407
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# Navigation路由，下层页面通过什么周期方法感知上层NavDestinationMode.DIALOG的弹出以及销毁

开发者可以使用observer对navDestination的生命周期进行统一管理，可参考：[on('navDestinationUpdate')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onnavdestinationupdate11)。

从API17开始，新增[onActive](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination#onactive17)、[onInactive](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination#oninactive17)生命周期，dialog销毁、弹出时会分别触发下层页面的onActive、onInactive生命周期。
