---
title: "ArkUI_TranslationOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-translationoptions
fileName: capi-arkui-nativemodule-arkui-translationoptions
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_TranslationOptions

```
typedef struct {...} ArkUI_TranslationOptions
```

#### Overview

Defines the translation options for component transition, used to set the translation distance of a component in the x, y, and z directions during the transition.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_type_visual.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float x | X-axis translation distance, in vp. Value principles: A positive value indicates translation to the right, a negative value indicates translation to the left, and **0** indicates no translation. Default value: **0**. |
| float y | Y-axis translation distance, in vp. Value principles: A positive value indicates translation downward, a negative value indicates translation upward, and **0** indicates no translation. Default value: **0**. |
| float z | Z-axis translation distance, in vp. Value principles: A positive value indicates translation toward the observer, a negative value indicates translation away from the observer, and **0** indicates no translation. When moving along the z-axis, since the observation point remains unchanged, the component will be scaled up as the value of **z** approaches the observation point and scaled down as it moves away. Default value: **0**. |
