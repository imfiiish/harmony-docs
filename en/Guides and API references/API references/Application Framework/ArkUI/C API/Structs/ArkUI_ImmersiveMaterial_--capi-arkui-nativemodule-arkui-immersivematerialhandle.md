---
title: "ArkUI_ImmersiveMaterial*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle
fileName: capi-arkui-nativemodule-arkui-immersivematerialhandle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_ImmersiveMaterial*

```
typedef struct ArkUI_ImmersiveMaterial* ArkUI_ImmersiveMaterialHandle
```

#### Overview

Defines the pointer to an immersive material object, which is used to implement immersive visual effects.

You can call [OH_ArkUI_NativeModule_ImmersiveMaterial_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_immersivematerial_create) to create an immersive material object. When the object is no longer used, you must call [OH_ArkUI_NativeModule_ImmersiveMaterial_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_immersivematerial_destroy) to destroy it to release resources, avoiding memory leakage.

**Since**: 26.0.0

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_material.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h)
