---
title: "云调试应用期间出现黑屏如何处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-79
fileName: faqs-app-debugging-79
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-11-06 07:36:34"
---
# 云调试应用期间出现黑屏如何处理

#### 问题现象

- 问题一：
  云真机设备勾选隐私政策后，进入登录页面时，云真机一直黑屏是什么原因？
- 问题二：
  为什么调试期间调试设备出现了黑屏？

#### 解决方案

- 问题一解决方案：
  由于应用自身登录页设置了防截屏，此时云真机会显示黑屏，有两种方案可选：
  1. 可以重新打包将防截屏开关关闭，参考文档如何实现防截屏功能。
  2. 通过点击“获取控件树”按钮启动辅助控件绘制功能来完成账号登录。详情请参见使用获取控件树按钮完成登录。
- 问题二解决方案：
  详情请参见[为什么调试期间调试设备出现了黑屏](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-faq-0000002254916526#section104351522193512)。
