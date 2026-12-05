---
title: "手势触发的前提"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-967
fileName: faqs-arkui-967
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:34"
---
# 手势触发的前提

#### 问题现象

Gesture手势一定要完成注册才能触发吗？

#### 解决方案

- 手势识别需要注册后才能触发。因为手势事件处理器是基于事件驱动的，只有已注册的手势会被系统监测和处理。因此，在为组件添加手势时，必须等待组件UI在视图上完全渲染后，通过操作组件来识别对应的手势，从而触发相应的回调。
- gesture、priorityGesture和parallelGesture当前不支持使用三目运算符（条件? 表达式1 : 表达式2）切换手势绑定，详细参考绑定手势方法。
