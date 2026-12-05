---
title: "xeg_gles_extension.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-gles-extension-8h
fileName: xengine-kit-xeg-gles-extension-8h
lang: cn
section: "指南与API参考 > API参考 > 图形 > XEngine Kit（GPU加速引擎服务） > C API > 头文件和结构体 > 头文件"
updated: "2026-11-30 07:15:37"
---
# xeg_gles_extension.h

#### 概述

XEngine扩展特性查询接口（OpenGL ES）。

**引用文件**：<xengine/xeg_gles_extension.h>

**库：** libxengine.so

**系统能力：** SystemCapability.Graphic.XEngine

**起始版本：** 5.0.0(12)

**相关模块：** [XEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine)

#### 汇总

#### 宏定义

| 名称 | 描述 |
| --- | --- |
| [XEG_EXTENSIONS](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_extensions) 0x01U | 作为[HMS_XEG_GetString](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring)接口的入参，以获取XEngine支持的OpenGL ES扩展特性。 |

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef const GLubyte *(GL_APIENTRYP [PFN_HMS_XEG_GETSTRING](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_getstring)) (GLenum name) | XEngine OpenGL ES扩展特性查询接口函数指针定义。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| const GLubyte * [HMS_XEG_GetString](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) (GLenum name) | XEngine OpenGL ES扩展特性查询接口。 |
