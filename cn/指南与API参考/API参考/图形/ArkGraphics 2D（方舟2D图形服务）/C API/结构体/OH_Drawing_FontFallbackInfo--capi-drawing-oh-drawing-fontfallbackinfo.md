---
title: "OH_Drawing_FontFallbackInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfallbackinfo
fileName: capi-drawing-oh-drawing-fontfallbackinfo
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# OH_Drawing_FontFallbackInfo

```
typedef struct OH_Drawing_FontFallbackInfo {...} OH_Drawing_FontFallbackInfo
```

#### 概述

备用字体信息结构体。

**起始版本：** 12

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_text_typography.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* language | 字体集所支持的语言类型，语言格式为bcp47。 |
| char* familyName | 字体家族名。 |
