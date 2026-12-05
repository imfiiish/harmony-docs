---
title: "OH_Drawing_RunBuffer"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-runbuffer
fileName: capi-drawing-oh-drawing-runbuffer
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# OH_Drawing_RunBuffer

```
typedef struct {...} OH_Drawing_RunBuffer
```

#### 概述

结构体用于描述一块内存，描述文字和位置信息。

**起始版本：** 11

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_text_blob.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-text-blob-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint16_t* glyphs | 存储字形索引。 |
| float* pos | 存储文字的位置。单位为物理像素px。 |
| char* utf8text | 存储文字UTF-8编码。 |
| uint32_t* clusters | 存储文字簇UTF-8编码（簇指的是集合）。 |
