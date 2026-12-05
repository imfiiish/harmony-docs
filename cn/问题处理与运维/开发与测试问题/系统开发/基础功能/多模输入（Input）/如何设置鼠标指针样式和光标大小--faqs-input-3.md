---
title: "如何设置鼠标指针样式和光标大小"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-input-3
fileName: faqs-input-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 多模输入（Input）"
updated: "2026-10-27 03:22:18"
---
# 如何设置鼠标指针样式和光标大小

#### 问题现象

如何修改鼠标指针的样式（例如更改为手形指针）以及调整鼠标光标的大小？

#### 解决方案

通过[pointer.setPointerStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-pointer#pointersetpointerstyle)设置鼠标样式类型为手形指针，另外模拟器没有鼠标，使用的是系统的鼠标，即[模拟器上不支持此能力](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-specification)。

使用pointer.setCustomCursor设置指定窗口的自定义光标样式，可通过修改自定义光标资源CustomCursor的pixelMap修改光标大小，例如修改[setCustomCursor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-pointer#pointersetcustomcursor15)示例代码中的desiredSize可改变光标大小。
