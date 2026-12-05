---
title: "ImageEffect_FilterDelegate"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageeffect-imageeffect-filterdelegate
fileName: capi-imageeffect-imageeffect-filterdelegate
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:34"
---
# ImageEffect_FilterDelegate

```
typedef struct ImageEffect_FilterDelegate {...} ImageEffect_FilterDelegate
```

#### 概述

自定义滤镜回调函数结构体。

**起始版本：** 12

**相关模块：** [ImageEffect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageeffect)

**所在头文件：** [image_effect_filter.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_EffectFilterDelegate_SetValue](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_setvalue) setValue | 参数设置函数指针。 |
| [OH_EffectFilterDelegate_Render](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_render) render | 滤镜渲染函数指针。 |
| [OH_EffectFilterDelegate_Save](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_save) save | 序列化效果器函数指针。 |
| [OH_EffectFilterDelegate_Restore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_restore) restore | 反序列化效果器函数指针。 |
