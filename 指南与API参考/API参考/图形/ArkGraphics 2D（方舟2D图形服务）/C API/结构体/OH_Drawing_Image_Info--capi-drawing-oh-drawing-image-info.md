---
title: "OH_Drawing_Image_Info"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info
fileName: capi-drawing-oh-drawing-image-info
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:34"
---
# OH_Drawing_Image_Info

```
typedef struct {...} OH_Drawing_Image_Info
```

#### 概述

定义图片信息结构体。

**起始版本：** 12

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t width | 宽度，单位为像素。 |
| int32_t height | 高度，单位为像素。 |
| [OH_Drawing_ColorFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_colorformat) colorType | 颜色类型[OH_Drawing_ColorFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_colorformat)。 |
| [OH_Drawing_AlphaFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_alphaformat) alphaType | 透明度类型[OH_Drawing_AlphaFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_alphaformat)。 |
