---
title: "ArkUI_LightEffectOptions*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptionshandle
fileName: capi-arkui-nativemodule-arkui-lighteffectoptionshandle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_LightEffectOptions*

```
typedef ArkUI_LightEffectOptions* ArkUI_LightEffectOptionsHandle
```

#### Overview

Defines the pointer to a light sensing interaction effect configuration object. You can use this pointer to set and manage the parameters of the light sensing interaction effect of immersive materials.

You must create a light sensing interaction effect configuration object by calling [OH_ArkUI_NativeModule_LightEffectOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_lighteffectoptions_create). After using the object, you must call [OH_ArkUI_NativeModule_LightEffectOptions_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_lighteffectoptions_destroy) to destroy it and release resources. Continuing to use the pointer after the destruction will lead to undefined behavior. The two APIs must be used in pairs. Failing to call **Destroy** to destroy the object will cause a resource leak.

**Since**: 26.0.0

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_material.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h)
