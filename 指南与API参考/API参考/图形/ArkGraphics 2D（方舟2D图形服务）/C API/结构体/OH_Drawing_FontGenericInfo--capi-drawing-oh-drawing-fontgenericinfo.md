---
title: "OH_Drawing_FontGenericInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-fontgenericinfo
fileName: capi-drawing-oh-drawing-fontgenericinfo
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:32"
---
# OH_Drawing_FontGenericInfo

```
typedef struct OH_Drawing_FontGenericInfo {...} OH_Drawing_FontGenericInfo
```

#### 概述

系统所支持的通用字体集信息结构体。

**起始版本：** 12

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_text_typography.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* familyName | 字体家族名。 |
| size_t aliasInfoSize | 别名字体列表的数量。 |
| size_t adjustInfoSize | 字重映射列表的数量。 |
| [OH_Drawing_FontAliasInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-fontaliasinfo)* aliasInfoSet | 别名字体列表。 |
| [OH_Drawing_FontAdjustInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-fontadjustinfo)* adjustInfoSet | 字重映射列表。 |
