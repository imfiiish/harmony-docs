---
title: "Navigation组件NavPathStack removeByName默认会有底部滑入滑出的动画，如何关闭动画"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-438
fileName: faqs-arkui-438
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# Navigation组件NavPathStack removeByName默认会有底部滑入滑出的动画，如何关闭动画

开发者可设置NavPathStack上的接口[disableAnimation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#disableanimation11)为true来关闭路由的跳转动画，disableAnimation同时控制removeByName等路由操作的动画开关。示例代码如下：

```
this.pageStack.disableAnimation(true);
```
