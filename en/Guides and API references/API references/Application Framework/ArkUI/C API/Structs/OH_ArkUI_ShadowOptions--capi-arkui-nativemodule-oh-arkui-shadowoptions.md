---
title: "OH_ArkUI_ShadowOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-shadowoptions
fileName: capi-arkui-nativemodule-oh-arkui-shadowoptions
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# OH_ArkUI_ShadowOptions

```
typedef struct OH_ArkUI_ShadowOptions OH_ArkUI_ShadowOptions
```

#### Overview

Defines shadow options for setting the shadow effect of a component, including attributes such as the shadow color, offset, blur radius, shadow type, and whether to fill.

Call [OH_ArkUI_ShadowOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#oh_arkui_shadowoptions_create) to create the corresponding shadow option object.

Call [OH_ArkUI_ShadowOptions_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#oh_arkui_shadowoptions_destroy) to destroy the shadow option object.

After the object is created, call the **OH_ArkUI_ShadowOptions_SetXXX** series APIs to set the specific styles to take effect, for example, call [OH_ArkUI_ShadowOptions_SetRadius](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#oh_arkui_shadowoptions_setradius) to set the shadow blur radius. If the object fails to be created (a null pointer is returned), calling the **SetXXX** series APIs will not take effect.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_type_visual.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h)
