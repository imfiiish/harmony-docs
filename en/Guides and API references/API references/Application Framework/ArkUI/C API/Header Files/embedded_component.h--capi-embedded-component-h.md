---
title: "embedded_component.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-embedded-component-h
fileName: capi-embedded-component-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:57:49"
---
# embedded_component.h

#### Overview

Defines the structs and APIs of the **EmbeddedComponent** component option (**ArkUI_EmbeddedComponentOption**). You can use these APIs to create and dispose of the component option object, and set the exception callback (**onError**) and normal exit callback (**onTerminated**) for the **EmbeddedComponent** component. This applies to scenarios where the **EmbeddedUIExtensionAbility** component needs to be embedded in an application and its lifecycle needs to be managed, and where exception and normal exit events need to be listened for, helping you flexibly handle state changes during component running.

**File to include:** <arkui/node_attributes/embedded_component.h>

**Library:** libace_ndk.z.so

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Since:** 12

**Related module:** [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Sample:** [embedded_component_sample](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/DocsSample/ArkUISample/UIExtensionAndAccessibility)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-abilitybase-want) | AbilityBase_Want | Declares **Want** of an ability. |
| [ArkUI_EmbeddedComponentOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-embeddedcomponentoption) | ArkUI_EmbeddedComponentOption | Defines the **EmbeddedComponentOption** parameter for **EmbeddedComponent**. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_EmbeddedComponentOption* OH_ArkUI_EmbeddedComponentOption_Create()](#oh_arkui_embeddedcomponentoption_create) | - | Creates an **EmbeddedComponent** option object. |
| [void OH_ArkUI_EmbeddedComponentOption_Dispose(ArkUI_EmbeddedComponentOption* option)](#oh_arkui_embeddedcomponentoption_dispose) | - | Disposes of the **EmbeddedComponent** component option object. |
| [void OH_ArkUI_EmbeddedComponentOption_SetOnError(ArkUI_EmbeddedComponentOption* option, void (*callback)(int32_t code, const char* name, const char* message))](#oh_arkui_embeddedcomponentoption_setonerror) | - | Sets the **onError** callback of the **EmbeddedComponent** component. This callback is triggered when an exception occurs during the running of the **EmbeddedComponent** component. |
| [void OH_ArkUI_EmbeddedComponentOption_SetOnTerminated(ArkUI_EmbeddedComponentOption* option, void (*callback)(int32_t code, AbilityBase_Want* want))](#oh_arkui_embeddedcomponentoption_setonterminated) | - | Sets the **onTerminated** callback of the **EmbeddedComponent** component. This callback is triggered when the **EmbeddedComponent** component exits normally. |

#### Function Description

#### OH_ArkUI_EmbeddedComponentOption_Create()

```
ArkUI_EmbeddedComponentOption* OH_ArkUI_EmbeddedComponentOption_Create()
```

**Description**

Creates an **EmbeddedComponent** component option object. The returned object needs to be disposed of by **OH_ArkUI_EmbeddedComponentOption_Dispose** when it is no longer used.

**Since:** 20

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_EmbeddedComponentOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-embeddedcomponentoption)* | Pointer to the **EmbeddedComponent** option object. |

#### OH_ArkUI_EmbeddedComponentOption_Dispose()

```
void OH_ArkUI_EmbeddedComponentOption_Dispose(ArkUI_EmbeddedComponentOption* option)
```

**Description**

Disposes of the **EmbeddedComponent** component option object. The object must be created by **OH_ArkUI_EmbeddedComponentOption_Create**, and it should not be used after being disposed of.

**Since:** 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_EmbeddedComponentOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-embeddedcomponentoption)* option | Pointer to the **EmbeddedComponent** component option object to be disposed of. It cannot be null and must be a valid object created by **OH_ArkUI_EmbeddedComponentOption_Create()**. |

#### OH_ArkUI_EmbeddedComponentOption_SetOnError()

```
void OH_ArkUI_EmbeddedComponentOption_SetOnError(ArkUI_EmbeddedComponentOption* option, void (*callback)(int32_t code, const char* name, const char* message))
```

**Description**

Sets the [onError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#onerror) callback for the **EmbeddedComponent** component. This callback is triggered when an error occurs during the running of the **EmbeddedComponent** component.

**Since:** 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_EmbeddedComponentOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-embeddedcomponentoption)* option | Pointer to the **EmbeddedComponent** option object. |
| void (*callback)(int32_t code, const char* name, const char* message) | Pointer to a custom callback. If this callback is not set, no callback is triggered when an exception occurs during the running of the **EmbeddedComponent** component. - **code**: error code returned when an exception occurs during the running of the component. For details about the error codes, see [UIExtension Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-uiextension). - **name**: name returned when an exception occurs during the running of the component. - **message**: detailed information returned when an exception occurs during the running of the component. |

#### OH_ArkUI_EmbeddedComponentOption_SetOnTerminated()

```
void OH_ArkUI_EmbeddedComponentOption_SetOnTerminated(ArkUI_EmbeddedComponentOption* option, void (*callback)(int32_t code, AbilityBase_Want* want))
```

**Description**

Sets the [onTerminated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#onterminated) callback for the **EmbeddedComponent** component. This callback is triggered when the **EmbeddedComponent** component exits properly.

**Since:** 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_EmbeddedComponentOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-embeddedcomponentoption)* option | Pointer to the **EmbeddedComponent** component option object. |
| void (*callback)(int32_t code, [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-abilitybase-want)* want) | Pointer to a custom callback. If this callback is not set, it is not triggered when the **EmbeddedComponent** component exits normally. - **code**: result code returned when the started [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability) exits. If **EmbeddedUIExtensionAbility** exits by calling [terminateSelfWithResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession#terminateselfwithresult), the result code is the value set by **EmbeddedUIExtensionAbility**. If **EmbeddedUIExtensionAbility** exits by calling [terminateSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession#terminateself), the result code is the default value **0**. - **want**: data returned when the started **EmbeddedUIExtensionAbility** exits. If **EmbeddedUIExtensionAbility** exits by calling [terminateSelfWithResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession#terminateselfwithresult), the returned data is the data set by **EmbeddedUIExtensionAbility**. If **EmbeddedUIExtensionAbility** exits by calling [terminateSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession#terminateself), the returned data is the default value. |
