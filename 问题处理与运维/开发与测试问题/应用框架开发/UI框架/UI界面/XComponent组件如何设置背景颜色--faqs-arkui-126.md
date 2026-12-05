---
title: "XComponent组件如何设置背景颜色"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-126
fileName: faqs-arkui-126
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# XComponent组件如何设置背景颜色

XComponent组件仅在XComponentType为TEXTURE时支持设置，XComponentType为SURFACE类型时不支持通用属性包括背景颜色设置，需采用EGL/OpenGLES或子组件内容设置。

**参考链接**

[XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-xcomponent)
