---
title: "ArkUI_CrossLanguageOption"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-crosslanguageoption
fileName: capi-arkui-nativemodule-arkui-crosslanguageoption
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_CrossLanguageOption

```
typedef struct ArkUI_CrossLanguageOption ArkUI_CrossLanguageOption
```

#### Overview

Defines a cross-language configuration option, which is used to configure the cross-language access capability of a target node, for example, whether cross-language attribute modification is allowed. Since API version 26.0.0, you can also configure cross-language operation status of a node tree.

**Since**: 15

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h)

**Related APIs**

| Name | Description |
| --- | --- |
| [OH_ArkUI_NodeUtils_SetCrossLanguageOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_nodeutils_setcrosslanguageoption) | Sets a cross-language configuration option for a target node. |
| [OH_ArkUI_NodeUtils_GetCrossLanguageOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_nodeutils_getcrosslanguageoption) | Obtains the cross-language configuration option of the target node. |
| [OH_ArkUI_CrossLanguageOption_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_crosslanguageoption_create) | Creates an instance of the cross-language configuration option. After using the instance, call [OH_ArkUI_CrossLanguageOption_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_crosslanguageoption_destroy) to destroy it. |
| [OH_ArkUI_CrossLanguageOption_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_crosslanguageoption_destroy) | Destroys an instance of the cross-language configuration option. |
| [OH_ArkUI_CrossLanguageOption_SetAttributeSettingStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_crosslanguageoption_setattributesettingstatus) | Sets whether cross-language attribute setting is allowed in the configuration option. |
| [OH_ArkUI_CrossLanguageOption_GetAttributeSettingStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_crosslanguageoption_getattributesettingstatus) | Checks whether cross-language attribute setting is allowed in the configuration option. |
| [OH_ArkUI_CrossLanguageOption_SetTreeOperatingStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_crosslanguageoption_settreeoperatingstatus) | Sets the node tree operation state of a cross-language configuration option. |
| [OH_ArkUI_CrossLanguageOption_GetTreeOperatingStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_crosslanguageoption_gettreeoperatingstatus) | Obtains the node tree operation state of a cross-language configuration option. |
