---
title: "ArkUI_CustomProperty"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customproperty
fileName: capi-arkui-nativemodule-arkui-customproperty
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_CustomProperty

```
typedef struct ArkUI_CustomProperty ArkUI_CustomProperty
```

#### Overview

Defines custom property information, which is used to represent the custom property of a component. You can use related APIs to add, remove, and obtain custom properties for ArkUI components, and obtain the string values of custom properties.

**Since**: 14

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h)

**Related APIs**

| Name | Description |
| --- | --- |
| [OH_ArkUI_NodeUtils_AddCustomProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_nodeutils_addcustomproperty) | Adds a custom property for the specified component. |
| [OH_ArkUI_NodeUtils_RemoveCustomProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_nodeutils_removecustomproperty) | Removes a custom property that has been set for the specified component. |
| [OH_ArkUI_NodeUtils_GetCustomProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_nodeutils_getcustomproperty) | Obtains the custom property of a component and returns an **ArkUI_CustomProperty** instance through a handle. |
| [OH_ArkUI_CustomProperty_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_customproperty_destroy) | Destroys an **ArkUI_CustomProperty** instance. |
| [OH_ArkUI_CustomProperty_GetStringValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_customproperty_getstringvalue) | Obtains the string value of a custom property. |
