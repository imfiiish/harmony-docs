---
title: "多线程调用OH_Drawing_CreateFontCollection崩溃"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkgraphics-2d-3
fileName: faqs-arkgraphics-2d-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 图形开发 > 2D图形（ArkGraphics 2D）"
updated: "2026-10-27 03:02:15"
---
# 多线程调用OH_Drawing_CreateFontCollection崩溃

#### 问题详情

多线程调用OH_Drawing_TypographyCreate函数时，handler = OH_Drawing_CreateTypographyHandler(typoStyle, OH_Drawing_CreateFontCollection())会导致崩溃，而单线程调用则不会。

#### 解决措施

该接口不支持多线程并发，但可以在异步线程中调用。
