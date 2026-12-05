---
title: "child_process_info.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-child-process-info-h
fileName: capi-child-process-info-h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Header Files"
updated: "2026-12-02 11:57:41"
---
# child_process_info.h

#### Overview

Defines the child process information types and accessor functions, which are used to obtain the handle to a single child process information by index from the child process information set in an application, and to obtain the PID, parent PID, and process name of a child process, as well as to release the child process information set.

**File to include:** <AbilityKit/ability_runtime/child_process_info.h>

**Library:** libability_runtime.so

**System capability:** SystemCapability.Ability.AbilityRuntime.Core

**Since:** 26.0.1

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AbilityRuntime_ChildProcessInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-info) | OH_AbilityRuntime_ChildProcessInfoHandle | Handle to the child process information. |
| [OH_AbilityRuntime_ChildProcessInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-infos) | OH_AbilityRuntime_ChildProcessInfosHandle | Handle to the collection of child process information. |

#### Functions

| Name | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_GetChildProcessInfoByIndex(OH_AbilityRuntime_ChildProcessInfosHandle infos, uint32_t index, OH_AbilityRuntime_ChildProcessInfoHandle *info)](#oh_abilityruntime_getchildprocessinfobyindex) | Obtains the handle to a specific child process information by index from the child process information set. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ChildProcessInfo_GetPid(OH_AbilityRuntime_ChildProcessInfoHandle info, int32_t *pid)](#oh_abilityruntime_childprocessinfo_getpid) | Obtains the PID of a child process. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ChildProcessInfo_GetParentPid(OH_AbilityRuntime_ChildProcessInfoHandle info, int32_t *parentPid)](#oh_abilityruntime_childprocessinfo_getparentpid) | Obtains the parent PID of a child process. |
| [AbilityRuntime_ErrorCode OH_AbilityRuntime_ChildProcessInfo_GetProcessName(OH_AbilityRuntime_ChildProcessInfoHandle info, char *processName, uint32_t processNameSize, uint32_t *requiredSize)](#oh_abilityruntime_childprocessinfo_getprocessname) | Obtains the process name of a child process. |
| [void OH_AbilityRuntime_ReleaseChildProcessInfos(OH_AbilityRuntime_ChildProcessInfosHandle *infos)](#oh_abilityruntime_releasechildprocessinfos) | Releases the child process information set. |

#### Function Description

#### OH_AbilityRuntime_GetChildProcessInfoByIndex()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_GetChildProcessInfoByIndex(OH_AbilityRuntime_ChildProcessInfosHandle infos, uint32_t index, OH_AbilityRuntime_ChildProcessInfoHandle *info)
```

**Description**

Obtains the handle to a specific child process information by index from the child process information set.

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ChildProcessInfosHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-infos) infos | Child process information set of all child processes in the application. |
| uint32_t index | Index of the child process information to obtain, which must be strictly less than the total number of child processes. |
| [OH_AbilityRuntime_ChildProcessInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-info) *info | Pointer to the single child process information handle at the corresponding index. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. ABILITY_RUNTIME_ERROR_CODE_NO_ERROR: API call succeeded. ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID: invalid parameter. |

#### OH_AbilityRuntime_ChildProcessInfo_GetPid()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ChildProcessInfo_GetPid(OH_AbilityRuntime_ChildProcessInfoHandle info, int32_t *pid)
```

**Description**

Obtains the PID of a child process.

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ChildProcessInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-info) info | Child process information handle, which must not be null. |
| int32_t *pid | Pointer to the PID of a child process, which must not be null. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | ABILITY_RUNTIME_ERROR_CODE_NO_ERROR - API call succeeded. ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID - invalid parameter. |

#### OH_AbilityRuntime_ChildProcessInfo_GetParentPid()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ChildProcessInfo_GetParentPid(OH_AbilityRuntime_ChildProcessInfoHandle info, int32_t *parentPid)
```

**Description**

Obtains the parent PID of a child process.

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ChildProcessInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-info) info | Child process information handle, which must not be null. |
| int32_t *parentPid | Pointer to the parent process PID, which must not be null. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | Result code. ABILITY_RUNTIME_ERROR_CODE_NO_ERROR: API call succeeded. ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID: invalid parameter. |

#### OH_AbilityRuntime_ChildProcessInfo_GetProcessName()

```
AbilityRuntime_ErrorCode OH_AbilityRuntime_ChildProcessInfo_GetProcessName(OH_AbilityRuntime_ChildProcessInfoHandle info, char *processName, uint32_t processNameSize, uint32_t *requiredSize)
```

**Description**

Obtains the process name of a child process.

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ChildProcessInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-info) info | Child process information handle, which must not be a null pointer. |
| char *processName | Buffer used to receive the process name. |
| uint32_t processNameSize | Buffer size in bytes, including the terminating null character. |
| uint32_t *requiredSize | Actual required size in bytes, including the terminating null character. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityRuntime_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-runtime-common-h#abilityruntime_errorcode) | ABILITY_RUNTIME_ERROR_CODE_NO_ERROR - API call succeeded. ABILITY_RUNTIME_ERROR_CODE_PARAM_INVALID - processName, info, or requiredSize is a null pointer, or processNameSize is 0. ABILITY_RUNTIME_ERROR_CODE_BUFFER_TOO_SMALL - The buffer is too small. |

#### OH_AbilityRuntime_ReleaseChildProcessInfos()

```
void OH_AbilityRuntime_ReleaseChildProcessInfos(OH_AbilityRuntime_ChildProcessInfosHandle *infos)
```

**Description**

Releases the child process information set.

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ChildProcessInfosHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-infos) *infos | Child process information set to release, which must not be null. After the release, the handle is set to NULL. |
