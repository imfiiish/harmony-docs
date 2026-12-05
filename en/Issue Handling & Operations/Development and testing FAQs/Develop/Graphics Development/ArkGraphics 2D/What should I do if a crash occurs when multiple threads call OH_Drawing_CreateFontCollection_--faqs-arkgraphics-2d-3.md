---
title: "What should I do if a crash occurs when multiple threads call OH_Drawing_CreateFontCollection?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-3
fileName: faqs-arkgraphics-2d-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:18"
---
# What should I do if a crash occurs when multiple threads call OH_Drawing_CreateFontCollection?

**Symptom**

When calling the **OH_Drawing_TypographyCreate** function is called in a multithreaded scenario, the code **handler = OH_Drawing_CreateTypographyHandler(typoStyle, OH_Drawing_CreateFontCollection())** tends to lead to a crash. However, this problem does not happen when the function is called in a single-threaded context.

**Solution**

This API does not support multithreaded concurrency but can be invoked in asynchronous threads.
