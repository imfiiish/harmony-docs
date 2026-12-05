---
title: "ArkUI_ImmersiveMaterial"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerial
fileName: capi-arkui-nativemodule-arkui-immersivematerial
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_ImmersiveMaterial

```
typedef struct ArkUI_ImmersiveMaterial ArkUI_ImmersiveMaterial
```

#### Overview

Defines an immersive material object on the native side, which provides adaptive visual effects based on the device computing power level.

The immersive material level varies depending on the device computing power level.

A material level is defined by [ArkUI_MaterialLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#arkui_materiallevel) and can be obtained through [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_getglobalmateriallevel).

On devices with high- and mid-level computing power, the filter and shadow ([NODE_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_shadow) or [NODE_CUSTOM_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_custom_shadow)) of the immersive material rendering layer are affected. On devices with low computing power, the background color ([NODE_BACKGROUND_COLOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-common#node_background_color)), border color ([NODE_BORDER_COLOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-layoutattributes#node_border_color)), border width ([NODE_BORDER_WIDTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-layoutattributes#node_border_width)), and shadow ([NODE_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_shadow) or [NODE_CUSTOM_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_custom_shadow)) are affected.

**Since**: 26.0.0

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_material.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h)
