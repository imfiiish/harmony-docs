---
title: "ImageEffect_FilterDelegate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageeffect-imageeffect-filterdelegate
fileName: capi-imageeffect-imageeffect-filterdelegate
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# ImageEffect_FilterDelegate

```
typedef struct ImageEffect_FilterDelegate {...} ImageEffect_FilterDelegate
```

#### Overview

The struct describes the callback functions of a custom image effect filter.

**Since**: 12

**Related module**: [ImageEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageeffect)

**Header file**: [image_effect_filter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_EffectFilterDelegate_SetValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_setvalue) setValue | Pointer to the parameter setting function. |
| [OH_EffectFilterDelegate_Render](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_render) render | Pointer to the filter rendering function. |
| [OH_EffectFilterDelegate_Save](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_save) save | Pointer to the filter serialization function. |
| [OH_EffectFilterDelegate_Restore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#oh_effectfilterdelegate_restore) restore | Pointer to the filter deserialization function. |
