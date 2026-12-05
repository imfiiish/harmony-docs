---
title: "modular_object_extension_context.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-context-h
fileName: capi-modular-object-extension-context-h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Header Files"
updated: "2026-12-02 11:58:38"
---
# modular_object_extension_context.h

#### Overview

Declares the context APIs of ModularObjectExtensionAbility, including starting a UIAbility, destroying the ModularObjectExtensionAbility itself, and creating and destroying IPC objects.

**File to include:** <AbilityKit/ability_runtime/modular_object_extension_context.h>

**Library:** libability_runtime.so

**System capability:** SystemCapability.Ability.AbilityRuntime.Core

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AbilityRuntime_ModularObjectExtensionContext*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioncontext8h) | OH_AbilityRuntime_ModObjExtensionContextHandle | Represents the handle to the context of ModularObjectExtensionAbility. |

#### Functions

| Name | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_GetBaseContext(OH_AbilityRuntime_ModObjExtensionContextHandle modObjExtensionContext, AbilityRuntime_ContextHandle* baseContext)](#oh_abilityruntime_modobjextensioncontext_getbasecontext) | Obtains the base context from the context of ModularObjectExtensionAbility. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_StartSelfUIAbility(OH_AbilityRuntime_ModObjExtensionContextHandle context, const AbilityBase_Want *want)](#oh_abilityruntime_modobjextensioncontext_startselfuiability) | Starts the UIAbility of the current app. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_StartSelfUIAbilityWithStartOptions(OH_AbilityRuntime_ModObjExtensionContextHandle context, const AbilityBase_Want *want, const AbilityRuntime_StartOptions *options)](#oh_abilityruntime_modobjextensioncontext_startselfuiabilitywithstartoptions) | Starts the UIAbility of the current app with StartOptions. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_TerminateSelf(OH_AbilityRuntime_ModObjExtensionContextHandle context)](#oh_abilityruntime_modobjextensioncontext_terminateself) | Destroys the ModularObjectExtensionAbility itself. |
| [OHIPCRemoteStub* OH_AbilityRuntime_ModObjExtensionContext_CreateIPCRemoteStub(OH_AbilityRuntime_ModObjExtensionContextHandle context, const char *descriptor, OH_OnRemoteRequestCallback requestCallback, OH_OnRemoteDestroyCallback destroyCallback, void *userData)](#oh_abilityruntime_modobjextensioncontext_createipcremotestub) | Creates an OHIPCRemoteStub object. The callbacks run on the thread specified by the ExtensionAbility. requestCallback and destroyCallback are executed sequentially on the thread determined by [OH_AbilityRuntime_ThreadMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_threadmode) of the ExtensionAbility. After [OH_AbilityRuntime_ModObjExtensionContext_DestroyIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-context-h#oh_abilityruntime_modobjextensioncontext_destroyipcremotestub) is called, no new requestCallback will be invoked, and destroyCallback is invoked only after the ongoing requestCallback completes. The caller must call [OH_AbilityRuntime_ModObjExtensionContext_DestroyIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-context-h#oh_abilityruntime_modobjextensioncontext_destroyipcremotestub) to destroy the returned object to avoid memory leaks. |
| [void OH_AbilityRuntime_ModObjExtensionContext_DestroyIPCRemoteStub(OH_AbilityRuntime_ModObjExtensionContextHandle context, OHIPCRemoteStub *stub)](#oh_abilityruntime_modobjextensioncontext_destroyipcremotestub) | Destroys the OHIPCRemoteStub object. |

#### Function Description

#### OH_AbilityRuntime_ModObjExtensionContext_GetBaseContext()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_GetBaseContext(OH_AbilityRuntime_ModObjExtensionContextHandle modObjExtensionContext, AbilityRuntime_ContextHandle* baseContext)
```

**Description**

Obtains the base context from the ModularObjectExtensionAbility context.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioncontext8h) modObjExtensionContext | Pointer to the ModularObjectExtensionAbility context. |
| AbilityRuntime_ContextHandle* baseContext | Pointer to [AbilityRuntime_ContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-abilityruntime-context8h), used to receive the result. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Parameter verification failed. |

#### OH_AbilityRuntime_ModObjExtensionContext_StartSelfUIAbility()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_StartSelfUIAbility(OH_AbilityRuntime_ModObjExtensionContextHandle context, const AbilityBase_Want *want)
```

**Description**

Starts the UIAbility of the current app.

**Required permissions:** ohos.permission.NDK_START_SELF_UI_ABILITY

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioncontext8h) context | Pointer to the ModularObjectExtensionAbility context. |
| const [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-want) *want | Want information required for starting the UIAbility of the current app. For details, see [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-want). |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The caller does not have the required permission. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The input parameter is invalid. [ABILITY_RUNTIME_ERROR_CODE_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The device does not support starting the UIAbility of the current app. [ABILITY_RUNTIME_ERROR_CODE_NO_SUCH_ABILITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The target ability does not exist. [ABILITY_RUNTIME_ERROR_CODE_INCORRECT_ABILITY_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The ability type is incorrect. [ABILITY_RUNTIME_ERROR_CODE_CROWDTEST_EXPIRED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The crowdtest app has expired. [ABILITY_RUNTIME_ERROR_CODE_WUKONG_MODE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The ability cannot be started in Wukong mode. [ABILITY_RUNTIME_ERROR_CODE_CONTROLLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The app is controlled. [ABILITY_RUNTIME_ERROR_CODE_EDM_CONTROLLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The app is controlled by EDM. [ABILITY_RUNTIME_ERROR_CODE_CROSS_APP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The caller attempts to start a different app. [ABILITY_RUNTIME_ERROR_CODE_INTERNAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) An internal error occurs. [ABILITY_RUNTIME_ERROR_CODE_NOT_TOP_ABILITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The caller process is not in the foreground. [ABILITY_RUNTIME_ERROR_CODE_MULTI_APP_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) App cloning and multi-instance are not supported. [ABILITY_RUNTIME_ERROR_CODE_INVALID_APP_INSTANCE_KEY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The app instance key is invalid. [ABILITY_RUNTIME_ERROR_CODE_UPPER_LIMIT_REACHED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The number of app instances has reached the upper limit. [ABILITY_RUNTIME_ERROR_MULTI_INSTANCE_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) App multi-instance is not supported. [ABILITY_RUNTIME_ERROR_CODE_APP_INSTANCE_KEY_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Setting APP_INSTANCE_KEY is not allowed. |

#### OH_AbilityRuntime_ModObjExtensionContext_StartSelfUIAbilityWithStartOptions()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_StartSelfUIAbilityWithStartOptions(OH_AbilityRuntime_ModObjExtensionContextHandle context, const AbilityBase_Want *want, const AbilityRuntime_StartOptions *options)
```

**Description**

Starts the UIAbility of the current app with StartOptions.

**Required permissions:** ohos.permission.NDK_START_SELF_UI_ABILITY

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioncontext8h) context | Pointer to the ModularObjectExtensionAbility context. |
| const [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-want) *want | Want information required for starting the UIAbility of the current app. For details, see [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-want). |
| const [AbilityRuntime_StartOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-startoptions) *options | StartOptions information required for starting the UIAbility of the current app. For details, see [AbilityRuntime_StartOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-startoptions). |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The caller does not have the required permission. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The input parameter is invalid. [ABILITY_RUNTIME_ERROR_CODE_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The device does not support starting the UIAbility of the current app. [ABILITY_RUNTIME_ERROR_CODE_NO_SUCH_ABILITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The target ability does not exist. [ABILITY_RUNTIME_ERROR_CODE_INCORRECT_ABILITY_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The ability type is incorrect. [ABILITY_RUNTIME_ERROR_CODE_CROWDTEST_EXPIRED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The crowdtest app has expired. [ABILITY_RUNTIME_ERROR_CODE_WUKONG_MODE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The ability cannot be started in Wukong mode. [ABILITY_RUNTIME_ERROR_CODE_CONTROLLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The app is controlled. [ABILITY_RUNTIME_ERROR_CODE_EDM_CONTROLLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The app is controlled by EDM. [ABILITY_RUNTIME_ERROR_CODE_CROSS_APP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The caller attempts to start a different app. [ABILITY_RUNTIME_ERROR_CODE_INTERNAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) An internal error occurs. [ABILITY_RUNTIME_ERROR_CODE_NOT_TOP_ABILITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The caller process is not in the foreground. [ABILITY_RUNTIME_ERROR_VISIBILITY_SETTING_DISABLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The visibility setting is disabled. [ABILITY_RUNTIME_ERROR_CODE_MULTI_APP_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) App cloning and multi-instance are not supported. [ABILITY_RUNTIME_ERROR_CODE_INVALID_APP_INSTANCE_KEY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The app instance key is invalid. [ABILITY_RUNTIME_ERROR_CODE_UPPER_LIMIT_REACHED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The number of app instances has reached the upper limit. [ABILITY_RUNTIME_ERROR_MULTI_INSTANCE_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) App multi-instance is not supported. [ABILITY_RUNTIME_ERROR_CODE_APP_INSTANCE_KEY_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Setting APP_INSTANCE_KEY is not allowed. |

#### OH_AbilityRuntime_ModObjExtensionContext_TerminateSelf()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ModObjExtensionContext_TerminateSelf(OH_AbilityRuntime_ModObjExtensionContextHandle context)
```

**Description**

Destroys the ModularObjectExtensionAbility itself.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioncontext8h) context | Pointer to the ModularObjectExtensionAbility context. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The input parameter is invalid. [ABILITY_RUNTIME_ERROR_CODE_WUKONG_MODE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The ability cannot be destroyed in Wukong mode. [ABILITY_RUNTIME_ERROR_CODE_CONTEXT_NOT_EXIST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The context does not exist. [ABILITY_RUNTIME_ERROR_CODE_INTERNAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Internal error. |

#### OH_AbilityRuntime_ModObjExtensionContext_CreateIPCRemoteStub()

```
OHIPCRemoteStub* OH_AbilityRuntime_ModObjExtensionContext_CreateIPCRemoteStub(OH_AbilityRuntime_ModObjExtensionContextHandle context, const char *descriptor, OH_OnRemoteRequestCallback requestCallback, OH_OnRemoteDestroyCallback destroyCallback, void *userData)
```

**Description**

Creates an OHIPCRemoteStub object. The callbacks run on the thread specified by the ExtensionAbility. requestCallback and destroyCallback are executed in sequence on the thread determined by the [OH_AbilityRuntime_ThreadMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_threadmode) of the ExtensionAbility. After [OH_AbilityRuntime_ModObjExtensionContext_DestroyIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-context-h#oh_abilityruntime_modobjextensioncontext_destroyipcremotestub) is called, no new requestCallback will be invoked, and destroyCallback is invoked only after the ongoing requestCallback completes. The caller must call [OH_AbilityRuntime_ModObjExtensionContext_DestroyIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-context-h#oh_abilityruntime_modobjextensioncontext_destroyipcremotestub) to destroy the returned object to avoid memory leaks.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioncontext8h) context | Pointer to the ModularObjectExtensionAbility context. |
| const char *descriptor | Pointer to the descriptor of the OHIPCRemoteStub object to create. It cannot be NULL. The string is copied internally during creation, and the caller can release the descriptor after this function returns. |
| OH_OnRemoteRequestCallback requestCallback | Callback used to process data requests. It cannot be NULL. |
| OH_OnRemoteDestroyCallback destroyCallback | Callback invoked when the object is destroyed. It can be NULL. |
| void *userData | Pointer to the user data. It can be NULL and must remain valid until the object is destroyed. |

**Returns**

| Type | Description |
| --- | --- |
| OHIPCRemoteStub* | Pointer to the created OHIPCRemoteStub object if the operation is successful; NULL otherwise. |

#### OH_AbilityRuntime_ModObjExtensionContext_DestroyIPCRemoteStub()

```
void OH_AbilityRuntime_ModObjExtensionContext_DestroyIPCRemoteStub(OH_AbilityRuntime_ModObjExtensionContextHandle context, OHIPCRemoteStub *stub)
```

**Description**

Destroys the OHIPCRemoteStub object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioncontext8h) context | Pointer to the ModularObjectExtensionAbility context. |
| OHIPCRemoteStub *stub | Pointer to the OHIPCRemoteStub object to destroy. |
