---
title: "wear_engine_slim.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wear-engine-slim-h
fileName: capi-wear-engine-slim-h
lang: en
section: "Guides and API references > API references > System > Hardware > Wear Engine Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:17"
---
# wear_engine_slim.h

#### Overview

Provides data interaction capabilities between dynamic libraries and apps.

**File to include:** <wear_engine_slim.h>

**Library:** libwear_engine_slim_ndk.so

**System capability:** SystemCapability.Health.WearEngine.Slim

**Since:** 26.0.1

**Related module:** [NativeBridge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [HMS_NativeBridge_OnGoingInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-ongoinginfo) | HMS_NativeBridge_OnGoingInfo | Information struct for controlling the display status of small icons. |
| [HMS_NativeBridge_AddrInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-addrinfo) | HMS_NativeBridge_AddrInfo | Struct of the app address information. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*HMS_NativeBridge_InstallerCallback)(const uint8_t resultCode, const void *resultMessage)](#hms_nativebridge_installercallback) | HMS_NativeBridge_InstallerCallback | Function used when the display duration of the app icon expires, the device sends a notification to the app through a callback. |
| [void HMS_NativeBridge_CallbackJs(const char* params, uint32_t useCallback, uint32_t context)](#hms_nativebridge_callbackjs) | - | Function called back from the dynamic library to the app. |
| [void HMS_NativeBridge_MemoryFree(const void *addrInfo)](#hms_nativebridge_memoryfree) | - | Function used to free the memory address. The same address cannot be freed repeatedly. |
| [void HMS_NativeBridge_SetOngoingDisplay(HMS_NativeBridge_OnGoingInfo info)](#hms_nativebridge_setongoingdisplay) | - | Function used to display an app running in the background as a small icon in the foreground. You can tap the small icon to start or enter the app. |

#### Function Description

#### HMS_NativeBridge_InstallerCallback()

```
typedef void (*HMS_NativeBridge_InstallerCallback)(const uint8_t resultCode, const void *resultMessage)
```

**Description**

Function used when the display duration of the app icon expires, the device sends a notification to the app through a callback.

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| const uint8_t resultCode | Error code. |
| const void *resultMessage | Error message. |

#### HMS_NativeBridge_CallbackJs()

```
void HMS_NativeBridge_CallbackJs(const char* params, uint32_t useCallback, uint32_t context)
```

**Description**

Function called back from the dynamic library to the app.

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| const char* params | Data transferred from the dynamic library to the app. |
| uint32_t useCallback | Callback function address called back from the dynamic library to the app. |
| uint32_t context | Context address called back from the dynamic library to the app. |

#### HMS_NativeBridge_MemoryFree()

```
void HMS_NativeBridge_MemoryFree(const void *addrInfo)
```

**Description**

Function used to free the memory address. The same address cannot be freed repeatedly.

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| const void *addrInfo | Pointer to the HMS_Native_AddrInfo struct. This parameter cannot be empty. |

#### HMS_NativeBridge_SetOngoingDisplay()

```
void HMS_NativeBridge_SetOngoingDisplay(HMS_NativeBridge_OnGoingInfo info)
```

**Description**

Function used to display an app running in the background as a small icon in the foreground. You can tap the small icon to start or enter the app.

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| [HMS_NativeBridge_OnGoingInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-ongoinginfo) info | Struct information used to control whether to display the small icon, which is passed by the app that calls this function. |
