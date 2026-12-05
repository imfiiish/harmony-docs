---
title: "modular_object_extension_manager.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h
fileName: capi-modular-object-extension-manager-h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Header Files"
updated: "2026-12-02 11:58:39"
---
# modular_object_extension_manager.h

#### Overview

Declares the APIs for managing ModularObjectExtensionAbility, including querying ModularObjectExtensionAbility information, connecting to and disconnecting from it. Developers can use the APIs provided by this module to query the information of all registered ModularObjectExtensionAbility instances in the current app (including the startup mode, process mode, thread mode, component name, and disabled state), and establish or disconnect the communication connection with ModularObjectExtensionAbility as needed.

**File to include:** <AbilityKit/ability_runtime/modular_object_extension_manager.h>

**Library:** libability_runtime.so

**System capability:** SystemCapability.Ability.AbilityRuntime.Core

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AbilityRuntime_ModularObjectExtensionInfo*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) | OH_AbilityRuntime_ModObjExtensionInfoHandle | Represents the information handle of a single ModularObjectExtensionAbility. This handle points to the complete information of a ModularObjectExtensionAbility, including the startup mode, process mode, thread mode, component name ([AbilityBase_Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-element)), and disabled state. |
| [OH_AbilityRuntime_AllModularObjectExtensionInfos*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h) | OH_AbilityRuntime_AllModObjExtensionInfosHandle | Represents the collection handle of the information of all ModularObjectExtensionAbility instances in the current app. This handle points to a collection that contains multiple [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) instances. You can use [OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getcountfromallmodobjextensioninfos) to obtain the number of elements in the collection, and use [OH_AbilityRuntime_GetModObjExtensionInfoByIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getmodobjextensioninfobyindex) to traverse by index and obtain the information of a single ModularObjectExtensionAbility. After use, release the collection through [OH_AbilityRuntime_ReleaseAllExtensionInfos](#oh_abilityruntime_releaseallextensioninfos). |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AbilityRuntime_LaunchMode](#oh_abilityruntime_launchmode) | OH_AbilityRuntime_LaunchMode | Defines the startup mode of ModularObjectExtensionAbility. |
| [OH_AbilityRuntime_ProcessMode](#oh_abilityruntime_processmode) | OH_AbilityRuntime_ProcessMode | Defines the process mode of ModularObjectExtensionAbility. |
| [OH_AbilityRuntime_ThreadMode](#oh_abilityruntime_threadmode) | OH_AbilityRuntime_ThreadMode | Defines the thread mode of ModularObjectExtensionAbility. |

#### Functions

| Name | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoLaunchMode(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, OH_AbilityRuntime_LaunchMode *launchMode)](#oh_abilityruntime_getmodularobjectextensioninfolaunchmode) | Obtains the startup mode from the specified ModularObjectExtensionAbility information. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoProcessMode(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, OH_AbilityRuntime_ProcessMode *processMode)](#oh_abilityruntime_getmodularobjectextensioninfoprocessmode) | Obtains the process mode from the specified ModularObjectExtensionAbility information. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoThreadMode(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, OH_AbilityRuntime_ThreadMode *threadMode)](#oh_abilityruntime_getmodularobjectextensioninfothreadmode) | Obtains the thread mode from the specified ModularObjectExtensionAbility information. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoElementName(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, AbilityBase_Element *element)](#oh_abilityruntime_getmodularobjectextensioninfoelementname) | Obtains the component name ([AbilityBase_Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-element)) from the specified ModularObjectExtensionAbility information. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoDisableState(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, bool *isDisabled)](#oh_abilityruntime_getmodularobjectextensioninfodisablestate) | Obtains the disabled state from the specified ModularObjectExtensionAbility information. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos(OH_AbilityRuntime_AllModObjExtensionInfosHandle *outOwnedAllExtensionInfos)](#oh_abilityruntime_acquireselfmodularobjectextensioninfos) | Obtains the information of all registered ModularObjectExtensionAbility instances of the current app. This API returns a handle to the information collection of all registered ModularObjectExtensionAbility instances of the current app. Developers can use [OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getcountfromallmodobjextensioninfos) and [OH_AbilityRuntime_GetModObjExtensionInfoByIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getmodobjextensioninfobyindex) to traverse each ModularObjectExtensionAbility information in the collection, and then obtain the startup mode, process mode, thread mode, and other attributes of each ModularObjectExtensionAbility. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ReleaseAllExtensionInfos(OH_AbilityRuntime_AllModObjExtensionInfosHandle *allExtensionInfos)](#oh_abilityruntime_releaseallextensioninfos) | Releases the ModularObjectExtensionAbility information collection obtained by [OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_acquireselfmodularobjectextensioninfos). When the ModularObjectExtensionAbility information collection is no longer needed, this API must be called to release the related resources to avoid memory leaks. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos(OH_AbilityRuntime_AllModObjExtensionInfosHandle allExtensionInfos, size_t *count)](#oh_abilityruntime_getcountfromallmodobjextensioninfos) | Obtains the number of ModularObjectExtensionAbility information items contained in the ModularObjectExtensionAbility information collection. The returned count can be used to determine the upper index limit when traversing the collection, and works with [OH_AbilityRuntime_GetModObjExtensionInfoByIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getmodobjextensioninfobyindex) to access each ModularObjectExtensionAbility information in the collection one by one. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModObjExtensionInfoByIndex(OH_AbilityRuntime_AllModObjExtensionInfosHandle allExtensionInfos, size_t index, OH_AbilityRuntime_ModObjExtensionInfoHandle *extensionInfo)](#oh_abilityruntime_getmodobjextensioninfobyindex) | Obtains the specified ModularObjectExtensionAbility information from the ModularObjectExtensionAbility information collection by index. The valid index range is [0, count), where count can be obtained by [OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getcountfromallmodobjextensioninfos). The obtained ModularObjectExtensionAbility information handle can be used to query the startup mode, process mode, thread mode, and other attributes of the ModularObjectExtensionAbility. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectModularObjectExtensionAbility(AbilityBase_Want *want, OH_AbilityRuntime_ConnectOptions *connectOptions, int64_t *connectionId)](#oh_abilityruntime_connectmodularobjectextensionability) | Connects to a ModularObjectExtensionAbility. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_DisconnectModularObjectExtensionAbility(int64_t connectionId)](#oh_abilityruntime_disconnectmodularobjectextensionability) | Disconnects from a ModularObjectExtensionAbility. |

#### Enum Description

#### OH_AbilityRuntime_LaunchMode

```
enum OH_AbilityRuntime_LaunchMode
```

**Description**

Defines the startup mode of ModularObjectExtensionAbility.

**Since**: 26.0.0

| Value | Description |
| --- | --- |
| OH_ABILITY_RUNTIME_LAUNCH_MODE_IN_PROCESS = 0 | Indicates that ModularObjectExtensionAbility will be started in the caller (client) process. In this mode, ModularObjectExtensionAbility shares the same process with the caller, which is suitable for scenarios that do not require process isolation. |
| OH_ABILITY_RUNTIME_LAUNCH_MODE_CROSS_PROCESS = 1 | Indicates that ModularObjectExtensionAbility can be started across processes. In this mode, ModularObjectExtensionAbility runs in an independent process, isolated from the caller process, which is suitable for scenarios that require process-level isolation to improve stability and security. |

#### OH_AbilityRuntime_ProcessMode

```
enum OH_AbilityRuntime_ProcessMode
```

**Description**

Defines the process mode of ModularObjectExtensionAbility.

**Since**: 26.0.0

| Value | Description |
| --- | --- |
| OH_ABILITY_RUNTIME_PROCESS_MODE_BUNDLE = 0 | Indicates that all ModularObjectExtensionAbility instances of the same app share one process. All instances run in the same process, reducing system resource consumption. |
| OH_ABILITY_RUNTIME_PROCESS_MODE_TYPE = 1 | Indicates that ModularObjectExtensionAbility instances with the same Ability name share one process. ModularObjectExtensionAbility instances with the same Ability name are assigned to the same process, while instances with different Ability names run in different processes. |
| OH_ABILITY_RUNTIME_PROCESS_MODE_INSTANCE = 2 | Indicates that each ModularObjectExtensionAbility instance exclusively occupies one process. Each ModularObjectExtensionAbility instance has an independent process space, achieving maximum process isolation. This mode is suitable for scenarios with extremely high requirements on stability and security. |

#### OH_AbilityRuntime_ThreadMode

```
enum OH_AbilityRuntime_ThreadMode
```

**Description**

Defines the thread mode of ModularObjectExtensionAbility.

**Since**: 26.0.0

| Value | Description |
| --- | --- |
| OH_ABILITY_RUNTIME_THREAD_MODE_BUNDLE = 0 | Indicates that all ModularObjectExtensionAbility instances of the same app share a thread. All instances are executed sequentially in the same thread, minimizing resource overhead, but avoid blocking other instances due to a single instance. |
| OH_ABILITY_RUNTIME_THREAD_MODE_TYPE = 1 | Indicates that ModularObjectExtensionAbility instances with the same Ability name share a thread. ModularObjectExtensionAbility instances with the same Ability name share a thread, while instances with different Ability names use different threads, balancing resource consumption and concurrency performance. |
| OH_ABILITY_RUNTIME_THREAD_MODE_INSTANCE = 2 | Indicates that each ModularObjectExtensionAbility instance exclusively occupies a thread. Each ModularObjectExtensionAbility instance has an independent thread without interfering with each other, suitable for scenarios requiring high concurrency or strict response time. |

#### Function Description

#### OH_AbilityRuntime_GetModularObjectExtensionInfoLaunchMode()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoLaunchMode(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, OH_AbilityRuntime_LaunchMode *launchMode)
```

**Description**

Obtains the startup mode from the specified ModularObjectExtensionAbility information.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) extensionInfo | Information handle of the target ModularObjectExtensionAbility. |
| [OH_AbilityRuntime_LaunchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_launchmode) *launchMode | Pointer to [OH_AbilityRuntime_LaunchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_launchmode), used to receive the startup mode. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) extensionInfo or launchMode is null. |

#### OH_AbilityRuntime_GetModularObjectExtensionInfoProcessMode()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoProcessMode(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, OH_AbilityRuntime_ProcessMode *processMode)
```

**Description**

Obtains the process mode from the specified ModularObjectExtensionAbility information.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) extensionInfo | Information handle of the target ModularObjectExtensionAbility. |
| [OH_AbilityRuntime_ProcessMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_processmode) *processMode | Pointer to [OH_AbilityRuntime_ProcessMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_processmode) for receiving the process mode. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) extensionInfo or processMode is null. |

#### OH_AbilityRuntime_GetModularObjectExtensionInfoThreadMode()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoThreadMode(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, OH_AbilityRuntime_ThreadMode *threadMode)
```

**Description**

Obtains the thread mode from the specified ModularObjectExtensionAbility information.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) extensionInfo | Information handle of the target ModularObjectExtensionAbility. |
| [OH_AbilityRuntime_ThreadMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_threadmode) *threadMode | Pointer to [OH_AbilityRuntime_ThreadMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_threadmode) used to receive the thread mode. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) extensionInfo or threadMode is null. |

#### OH_AbilityRuntime_GetModularObjectExtensionInfoElementName()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoElementName(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, AbilityBase_Element *element)
```

**Description**

Gets the component name ([AbilityBase_Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-element)) from the specified ModularObjectExtensionAbility information. The bundleName, moduleName, and abilityName in element are non-owning pointers that point to the internal data of extensionInfo. Do not release them separately. They are available only while extensionInfo is valid.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) extensionInfo | Information handle of the target ModularObjectExtensionAbility. |
| [AbilityBase_Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-element) *element | Pointer to [AbilityBase_Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-element) for receiving the component name. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) extensionInfo or element is null. |

#### OH_AbilityRuntime_GetModularObjectExtensionInfoDisableState()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModularObjectExtensionInfoDisableState(OH_AbilityRuntime_ModObjExtensionInfoHandle extensionInfo, bool *isDisabled)
```

**Description**

Obtains the disabled state from the specified ModularObjectExtensionAbility information.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) extensionInfo | Information handle of the target ModularObjectExtensionAbility. |
| bool *isDisabled | Pointer to the boolean value used to receive the disabled state. The value **true** indicates that the ability is disabled and other apps are not allowed to connect to it; the value **false** indicates that the ability is not disabled and other apps are allowed to connect to it. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode): the API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode): extensionInfo or isDisabled is null. |

#### OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos(OH_AbilityRuntime_AllModObjExtensionInfosHandle *outOwnedAllExtensionInfos)
```

**Description**

Gets the information about all registered ModularObjectExtensionAbility instances of the current application and returns a handle to the ModularObjectExtensionAbility information set. Use [OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getcountfromallmodobjextensioninfos) to obtain the information count of the set, and use [OH_AbilityRuntime_GetModObjExtensionInfoByIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getmodobjextensioninfobyindex) to traverse each ModularObjectExtensionAbility information by index to obtain attributes such as the launch mode, process mode, and thread mode. After use, call [OH_AbilityRuntime_ReleaseAllExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_releaseallextensioninfos) to release the handle to avoid memory leaks.

**Since**: 26.0.0

**Device behavior difference**: This API can be called normally only on PC/2in1 devices. On other devices, it returns the ABILITY_RUNTIME_ERROR_CODE_NOT_SUPPORTED error code.

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_AllModObjExtensionInfosHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h) *outOwnedAllExtensionInfos | Pointer to [OH_AbilityRuntime_AllModObjExtensionInfosHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h) for receiving the ModularObjectExtensionAbility information collection. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) outOwnedAllExtensionInfos is null. [ABILITY_RUNTIME_ERROR_CODE_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The device does not support this operation. |

#### OH_AbilityRuntime_ReleaseAllExtensionInfos()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ReleaseAllExtensionInfos(OH_AbilityRuntime_AllModObjExtensionInfosHandle *allExtensionInfos)
```

**Description**

Releases the ModularObjectExtensionAbility information collection obtained by [OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_acquireselfmodularobjectextensioninfos). When the ModularObjectExtensionAbility information collection is no longer needed, you must call this API to release the related resources to avoid memory leaks.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_AllModObjExtensionInfosHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h) *allExtensionInfos | Pointer to the handle of the ModularObjectExtensionAbility information collection to be released. After the release, this pointer is set to null. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) allExtensionInfos is null. |

**Reference**

[OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_acquireselfmodularobjectextensioninfos)

#### OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos(OH_AbilityRuntime_AllModObjExtensionInfosHandle allExtensionInfos, size_t *count)
```

**Description**

Obtains the number of ModularObjectExtensionAbility information items contained in the ModularObjectExtensionAbility information collection. The returned count can be used to determine the upper limit of the index when traversing the collection, and works with [OH_AbilityRuntime_GetModObjExtensionInfoByIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getmodobjextensioninfobyindex) to access each ModularObjectExtensionAbility information item in the collection.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_AllModObjExtensionInfosHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h) allExtensionInfos | Handle to the ModularObjectExtensionAbility information collection. |
| size_t *count | Pointer to a size_t used to receive the number of ModularObjectExtensionAbility information items. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) allExtensionInfos or count is null. |

#### OH_AbilityRuntime_GetModObjExtensionInfoByIndex()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetModObjExtensionInfoByIndex(OH_AbilityRuntime_AllModObjExtensionInfosHandle allExtensionInfos, size_t index, OH_AbilityRuntime_ModObjExtensionInfoHandle *extensionInfo)
```

**Description**

Obtains the specified ModularObjectExtensionAbility information from the ModularObjectExtensionAbility information collection by index. The valid index range is [0, count), where count can be obtained through [OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getcountfromallmodobjextensioninfos). The obtained ModularObjectExtensionAbility information handle can be used to query the startup mode, process mode, thread mode, and other attributes of the ModularObjectExtensionAbility. The returned extensionInfo is a non-owning handle that points to the internal storage of the allExtensionInfos collection. Do not release it separately. It is available only while allExtensionInfos is valid.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_AllModObjExtensionInfosHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h) allExtensionInfos | Handle to the ModularObjectExtensionAbility information collection. |
| size_t index | Index of the target ModularObjectExtensionAbility information in the collection, which must be less than the information count contained in the collection. |
| [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) *extensionInfo | Pointer to [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h), used to receive the ModularObjectExtensionAbility information handle at the specified index. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) allExtensionInfos or extensionInfo is null, or index is greater than or equal to the information count of ModularObjectExtensionAbility in the collection. |

#### OH_AbilityRuntime_ConnectModularObjectExtensionAbility()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ConnectModularObjectExtensionAbility(AbilityBase_Want *want, OH_AbilityRuntime_ConnectOptions *connectOptions, int64_t *connectionId)
```

**Description**

Connects to a ModularObjectExtensionAbility.

**Since**: 26.0.0

**Device behavior difference:** This API can be called normally only on PC/2-in-1 devices. On other devices, it returns the error code ABILITY_RUNTIME_ERROR_CODE_NOT_SUPPORTED.

**Parameters**

| Name | Description |
| --- | --- |
| AbilityBase_Want *want | Want information required for connecting to the ModularObjectExtensionAbility. For details, see [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase-want). |
| OH_AbilityRuntime_ConnectOptions *connectOptions | Connection options. For details, see [OH_AbilityRuntime_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-connectoptions). |
| int64_t *connectionId | Pointer to an int64_t used to receive the connection ID. It can be used in a subsequent call to [OH_AbilityRuntime_DisconnectModularObjectExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_disconnectmodularobjectextensionability). |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Returns a specific error code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The input parameter is invalid. [ABILITY_RUNTIME_ERROR_CODE_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The device does not support connecting to a ModularObjectExtensionAbility. [ABILITY_RUNTIME_ERROR_CODE_NO_SUCH_ABILITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The target ability does not exist. [ABILITY_RUNTIME_ERROR_CODE_INCORRECT_ABILITY_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The ability type is incorrect. [ABILITY_RUNTIME_ERROR_CODE_VISIBILITY_VERIFICATION_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The invisible component cannot be started. [ABILITY_RUNTIME_ERROR_CODE_STATIC_CFG_PERMISSION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The specified process does not have the required permission. [ABILITY_RUNTIME_ERROR_CODE_CROSS_USER_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Cross-user operations are not allowed. [ABILITY_RUNTIME_ERROR_CODE_CROWDTEST_EXPIRED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The crowdtest app has expired. [ABILITY_RUNTIME_ERROR_CODE_INTERNAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Internal error. [ABILITY_RUNTIME_ERROR_CODE_NOT_TOP_ABILITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The caller process is not in the foreground. [ABILITY_RUNTIME_ERROR_CODE_UPPER_LIMIT_REACHED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The number of instances of abilities with the same name exceeds 20. [ABILITY_RUNTIME_ERROR_CODE_NO_RUNNING_ABILITIES_WITH_UI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The target app has no running UIAbility or UIExtensionAbility. [ABILITY_RUNTIME_ERROR_CODE_UPPER_RATE_LIMIT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call frequency is too high, exceeding 20 times per second. [ABILITY_RUNTIME_ERROR_CODE_UPPER_CONNECTION_NUMBER_LIMIT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) A process can connect to at most 5 abilities with the same name. [ABILITY_RUNTIME_ERROR_CODE_CROSS_APP_IN_PROCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) In [OH_ABILITY_RUNTIME_LAUNCH_MODE_IN_PROCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_launchmode) mode, the caller and the target ability are not in the same app. |

#### OH_AbilityRuntime_DisconnectModularObjectExtensionAbility()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_DisconnectModularObjectExtensionAbility(int64_t connectionId)
```

**Description**

Disconnects from the ModularObjectExtensionAbility.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| int64_t connectionId | Connection ID, returned by [OH_AbilityRuntime_ConnectModularObjectExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_connectmodularobjectextensionability). |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. [ABILITY_RUNTIME_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The API call is successful. [ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) The input parameter is invalid. [ABILITY_RUNTIME_ERROR_CODE_INTERNAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) Internal error. |
