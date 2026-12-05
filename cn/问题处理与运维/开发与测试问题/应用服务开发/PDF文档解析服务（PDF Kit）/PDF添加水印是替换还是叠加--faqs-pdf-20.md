---
title: "PDF添加水印是替换还是叠加"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-pdf-20
fileName: faqs-pdf-20
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > PDF文档解析服务（PDF Kit）"
updated: "2026-10-27 03:02:28"
---
# PDF添加水印是替换还是叠加

#### 问题现象

PDF添加水印、背景、前景方法的行为是替换还是叠加？

#### 解决方案

水印、背景、前景均以独立图层叠加到原始文档上。

PDF原始内容不受影响，仅新增装饰性图层（水印/背景等）。

可同时叠加多种元素（如文本水印+图片背景），通过opacity控制层叠效果。
