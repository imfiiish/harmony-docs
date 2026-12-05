---
title: "如何在可滚动的容器组件中实现曝光埋点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-7
fileName: faqs-arkui-7
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:10"
---
# 如何在可滚动的容器组件中实现曝光埋点

- 组件可见范围占比可以使用onVisibleAreaChange事件来监听组件可见区域变化事件。
- 在 Scroll 组件中，滚动停止时有onScrollStop事件，可以获取组件的滑动状态。
- 组件的布局改变可以使用onAreaChange事件来监听组件区域变化事件。
