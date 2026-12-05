---
title: "OH_Drawing_FontAliasInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-fontaliasinfo
fileName: capi-drawing-oh-drawing-fontaliasinfo
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:32"
---
# OH_Drawing_FontAliasInfo

```
typedef struct OH_Drawing_FontAliasInfo {...} OH_Drawing_FontAliasInfo
```

#### 概述

别名字体信息结构体。

**起始版本：** 12

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_text_typography.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* familyName | 字体家族名。 |
| int weight | 字体字重值，当字重值大于0时，表示此字体集只包含所指定字重的字体，当字重值等于0时，表示此字体集包含所有字体。 |
