---
title: "connect_options.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h
fileName: capi-connect-options-h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Header Files"
updated: "2026-12-02 11:57:20"
---
# connect_options.h

#### Overview

Declares the connection options of an ExtensionAbility, including the callbacks for connection success, disconnection, and connection failure.

**Reference file:** <AbilityKit/ability_runtime/connect_options.h>

**Library:** libability_runtime.so

**System capability:** SystemCapability.Ability.AbilityRuntime.Core

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) | OH_AbilityRuntime_ConnectOptions | Defines the OH_AbilityRuntime_ConnectOptions struct type. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_AbilityRuntime_ConnectOptions_OnConnectCallback)(OH_AbilityRuntime_ConnectOptions *connectOptions, AbilityBase_Element *element, OHIPCRemoteProxy *proxy)](#oh_abilityruntime_connectoptions_onconnectcallback) | OH_AbilityRuntime_ConnectOptions_OnConnectCallback | Callback triggered when the connection succeeds. |
| [typedef void (*OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback)(OH_AbilityRuntime_ConnectOptions *connectOptions, AbilityBase_Element *element)](#oh_abilityruntime_connectoptions_ondisconnectcallback) | OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback | Callback triggered when the connection is disconnected. |
| [typedef void (*OH_AbilityRuntime_ConnectOptions_OnFailedCallback)(OH_AbilityRuntime_ConnectOptions *connectOptions, AbilityRuntime_ErrorCode code)](#oh_abilityruntime_connectoptions_onfailedcallback) | OH_AbilityRuntime_ConnectOptions_OnFailedCallback | Callback triggered when the connection fails. |
| [OH_AbilityRuntime_ConnectOptions* OH_AbilityRuntime_CreateConnectOptions()](#oh_abilityruntime_createconnectoptions) | - | Creates a ConnectOptions object. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_DestroyConnectOptions(OH_AbilityRuntime_ConnectOptions *connectOptions)](#oh_abilityruntime_destroyconnectoptions) | - | Destroys the specified ConnectOptions object. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectOptions_SetOnConnectCallback(OH_AbilityRuntime_ConnectOptions *connectOptions, OH_AbilityRuntime_ConnectOptions_OnConnectCallback onConnectCallback)](#oh_abilityruntime_connectoptions_setonconnectcallback) | - | Sets the connection success callback [OH_AbilityRuntime_ConnectOptions_OnConnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onconnectcallback) in [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions). |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectOptions_SetOnDisconnectCallback(OH_AbilityRuntime_ConnectOptions *connectOptions, OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback onDisconnectCallback)](#oh_abilityruntime_connectoptions_setondisconnectcallback) | - | Sets the disconnection callback [OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_ondisconnectcallback) in [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions). |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectOptions_SetOnFailedCallback(OH_AbilityRuntime_ConnectOptions *connectOptions, OH_AbilityRuntime_ConnectOptions_OnFailedCallback onFailedCallback)](#oh_abilityruntime_connectoptions_setonfailedcallback) | - | Sets the connection failure callback [OH_AbilityRuntime_ConnectOptions_OnFailedCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onfailedcallback) in [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions). |

#### Function Description

#### OH_AbilityRuntime_ConnectOptions_OnConnectCallback()

```
typedef void (*OH_AbilityRuntime_ConnectOptions_OnConnectCallback)(OH_AbilityRuntime_ConnectOptions *connectOptions, AbilityBase_Element *element, OHIPCRemoteProxy *proxy)
```

**Description**

Triggered when the connection succeeds.

**Since**: 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| OH_AbilityRuntime_ConnectOptions *connectOptions | Pointer to the [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) instance. |
| [AbilityBase_Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-element) *element | Component name of the ExtensionAbility. |
| [OHIPCRemoteProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremoteproxy) *proxy | Remote object instance. |

#### OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback()

```
typedef void (*OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback)(OH_AbilityRuntime_ConnectOptions *connectOptions, AbilityBase_Element *element)
```

**Description**

Triggered when a connection is disconnected.

**Since**: 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| OH_AbilityRuntime_ConnectOptions *connectOptions | Pointer to the [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) instance. |
| [AbilityBase_Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-element) *element | Indicates the component name of the ExtensionAbility. |

#### OH_AbilityRuntime_ConnectOptions_OnFailedCallback()

```
typedef void (*OH_AbilityRuntime_ConnectOptions_OnFailedCallback)(OH_AbilityRuntime_ConnectOptions *connectOptions, AbilityRuntime_ErrorCode code)
```

**Description**

Called when the connection fails.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| OH_AbilityRuntime_ConnectOptions *connectOptions | Pointer to the [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) instance. |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) code | Error code of the failure. |

#### OH_AbilityRuntime_CreateConnectOptions()

```
OH_AbilityRuntime_ConnectOptions* OH_AbilityRuntime_CreateConnectOptions()
```

**Description**

Creates a ConnectOptions object.

**Since**: 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| [OH_AbilityRuntime_ConnectOptions*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) | Pointer to the newly created OH_AbilityRuntime_ConnectOptions object. The caller must call [OH_AbilityRuntime_DestroyConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_destroyconnectoptions) to destroy the returned object to avoid memory leaks. |

#### OH_AbilityRuntime_DestroyConnectOptions()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_DestroyConnectOptions(OH_AbilityRuntime_ConnectOptions *connectOptions)
```

**Description**

Destroys the specified ConnectOptions object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) *connectOptions | Pointer to the [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) instance to destroy. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns the specified error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The operation is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) connectOptions is invalid. |

#### OH_AbilityRuntime_ConnectOptions_SetOnConnectCallback()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectOptions_SetOnConnectCallback(OH_AbilityRuntime_ConnectOptions *connectOptions, OH_AbilityRuntime_ConnectOptions_OnConnectCallback onConnectCallback)
```

**Description**

Sets the connection success callback [OH_AbilityRuntime_ConnectOptions_OnConnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onconnectcallback) in [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) *connectOptions | Pointer to the [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) instance to set. |
| [OH_AbilityRuntime_ConnectOptions_OnConnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onconnectcallback) onConnectCallback | Indicates the [OH_AbilityRuntime_ConnectOptions_OnConnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onconnectcallback) callback to set. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns the specified error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) API call success. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Parameter validation failure. |

#### OH_AbilityRuntime_ConnectOptions_SetOnDisconnectCallback()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectOptions_SetOnDisconnectCallback(OH_AbilityRuntime_ConnectOptions *connectOptions, OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback onDisconnectCallback)
```

**Description**

Sets the disconnect callback [OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_ondisconnectcallback) in [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) *connectOptions | Pointer to the [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) instance to set. |
| [OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_ondisconnectcallback) onDisconnectCallback | Indicates the [OH_AbilityRuntime_ConnectOptions_OnDisconnectCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_ondisconnectcallback) callback to set. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns the specified error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Parameter validation failed. |

#### OH_AbilityRuntime_ConnectOptions_SetOnFailedCallback()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectOptions_SetOnFailedCallback(OH_AbilityRuntime_ConnectOptions *connectOptions, OH_AbilityRuntime_ConnectOptions_OnFailedCallback onFailedCallback)
```

**Description**

Sets the connection failure callback [OH_AbilityRuntime_ConnectOptions_OnFailedCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onfailedcallback) in [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) *connectOptions | Pointer to the [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions) instance to set. |
| [OH_AbilityRuntime_ConnectOptions_OnFailedCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onfailedcallback) onFailedCallback | Indicates the [OH_AbilityRuntime_ConnectOptions_OnFailedCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-connect-options-h#oh_abilityruntime_connectoptions_onfailedcallback) callback to set. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns the specified error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Parameter validation failed. |
