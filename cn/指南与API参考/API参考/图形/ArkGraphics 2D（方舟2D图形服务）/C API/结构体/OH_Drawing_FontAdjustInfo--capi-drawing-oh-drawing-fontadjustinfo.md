---
title: "OH_Drawing_FontAdjustInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-fontadjustinfo
fileName: capi-drawing-oh-drawing-fontadjustinfo
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# OH_Drawing_FontAdjustInfo

```
typedef struct OH_Drawing_FontAdjustInfo {...} OH_Drawing_FontAdjustInfo
```

#### 概述

字重映射信息结构体。

**起始版本：** 12

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_text_typography.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int weight | 字体原本的字重值。 |
| int to | 字体在应用中显示的字重值。 |
