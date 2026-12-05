---
title: "在容器组件嵌套的场景下，如何解决手势拖拽事件出现错乱的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-172
fileName: faqs-arkui-172
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:33"
---
# 在容器组件嵌套的场景下，如何解决手势拖拽事件出现错乱的问题

PanGesture用于触发拖动手势事件。滑动的最小距离distance默认为5vp，设置distance值为1可提高灵敏度，防止事件错乱。

**参考链接**

[PanGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pangesture)
