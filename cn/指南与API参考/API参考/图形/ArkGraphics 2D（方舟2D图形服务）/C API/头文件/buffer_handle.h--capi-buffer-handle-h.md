---
title: "buffer_handle.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-buffer-handle-h
fileName: capi-buffer-handle-h
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 头文件"
updated: "2026-11-30 07:15:35"
---
# buffer_handle.h

#### 概述

定义NativeWindow模块使用的BufferHandle的结构体。

**引用文件：** <native_window/buffer_handle.h>

**库：** libnative_window.so

**系统能力：** SystemCapability.Graphic.Graphic2D.NativeWindow

**起始版本：** 8

**相关模块：** [NativeWindow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativewindow)

#### 汇总

#### 结构体

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [BufferHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativewindow-bufferhandle) | BufferHandle | 缓冲区句柄，用于对缓冲区的信息传递和获取。句柄包含了缓冲区的文件描述符、尺寸、格式、用途、虚拟地址、共享内存键、物理地址、自定义数据。 |
