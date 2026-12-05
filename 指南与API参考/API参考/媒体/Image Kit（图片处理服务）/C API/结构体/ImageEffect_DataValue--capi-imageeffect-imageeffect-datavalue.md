---
title: "ImageEffect_DataValue"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageeffect-imageeffect-datavalue
fileName: capi-imageeffect-imageeffect-datavalue
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:34"
---
# ImageEffect_DataValue

```
typedef union ImageEffect_DataValue {...} ImageEffect_DataValue
```

#### 概述

数据值联合体。

**起始版本：** 12

**相关模块：** [ImageEffect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageeffect)

**所在头文件：** [image_effect_filter.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t int32Value | 整型值，对应[EFFECT_DATA_TYPE_INT32](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype)。 |
| float floatValue | 单精度浮点值，对应[EFFECT_DATA_TYPE_FLOAT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype)。 |
| double doubleValue | 双精度浮点值，对应[EFFECT_DATA_TYPE_DOUBLE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype)。 |
| char charValue | 字节值，对应[EFFECT_DATA_TYPE_CHAR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype)。 |
| long longValue | 长整型值，对应[EFFECT_DATA_TYPE_LONG](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype)。 |
| bool boolValue | 布尔值，对应[EFFECT_DATA_TYPE_BOOL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype)。 |
| void *ptrValue | 指针值，对应[EFFECT_DATA_TYPE_PTR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype)。 |
