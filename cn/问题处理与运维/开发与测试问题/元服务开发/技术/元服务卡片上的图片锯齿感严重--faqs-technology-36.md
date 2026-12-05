---
title: "元服务卡片上的图片锯齿感严重"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-36
fileName: faqs-technology-36
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:26"
---
# 元服务卡片上的图片锯齿感严重

#### 问题现象

元服务主项目和卡片使用同一个图片，卡片中图片就显得锯齿感很严重。

#### 解决方案

当原图分辨率较低并且放大显示时，图片会模糊出现锯齿。可以使用interpolation属性对图片进行插值，使图片显示得更清晰，代码可以参考[图片插值](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-graphics-display#图片插值)。
