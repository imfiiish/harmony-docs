---
title: "ArkUI中icon资源锯齿感严重"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-114
fileName: faqs-arkui-114
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# ArkUI中icon资源锯齿感严重

**解决方案**

Image组件的插值效果interpolation默认为ImageInterpolation.None，可能会导致锯齿问题，因此可以通过设置interpolation为High/Medium/Low来减少锯齿效果。

**参考链接**

[ImageInterpolation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#imageinterpolation)
