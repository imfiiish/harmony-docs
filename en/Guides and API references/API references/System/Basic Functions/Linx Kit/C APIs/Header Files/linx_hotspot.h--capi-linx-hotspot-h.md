---
title: "linx_hotspot.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-linx-hotspot-h
fileName: capi-linx-hotspot-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Linx Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:17"
---
# linx_hotspot.h

#### Overview

Defines Hotspot Accelerate APIs, which accelerate hotspot functions and processes in a thread. By identifying and optimizing these hotspot functions and processes during thread execution, the APIs improve thread execution efficiency.

**File to include:** <LinxKit/linx_hotspot.h>

**Library:** liblinx.so

**System capability:** SystemCapability.Commonlibrary.Linx

**Since:** 26.0.0

**Related module:** [hotspot-accelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hotspot-accelerate)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [int32_t HMS_LINX_HotspotAccelerateInit(void)](#hms_linx_hotspotaccelerateinit) | Initializes the Hotspot Accelerate function. |
| [int32_t HMS_LINX_HotspotAccelerateBegin(uint32_t *ctx)](#hms_linx_hotspotacceleratebegin) | Starts hotspot acceleration. |
| [int32_t HMS_LINX_HotspotAccelerateEnd(uint32_t ctx)](#hms_linx_hotspotaccelerateend) | Stops hotspot acceleration. |

#### Function Description

#### HMS_LINX_HotspotAccelerateInit()

```
int32_t HMS_LINX_HotspotAccelerateInit(void)
```

**Description**

Initializes the Hotspot Accelerate function.

Note: Before calling other functions related to Hotspot Accelerate, ensure that this function has been successfully called to complete necessary initialization. Otherwise, error code [1026800001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-hotspot-accelerate#section1026800001-api-not-initialized-properly) may be returned.

**Since:** 26.0.0

**Returns**

| Return Value | Description |
| --- | --- |
| int32_t 0 | Success. |
| int32_t 801 | Device does not support this API. |

#### HMS_LINX_HotspotAccelerateBegin()

```
int32_t HMS_LINX_HotspotAccelerateBegin(uint32_t *ctx)
```

**Description**

Starts hotspot acceleration. After this function is called, the system starts the acceleration of hotspot processes.

NOTE

- Multiple threads can call this function concurrently, but each thread must use a unique and valid context index.
- Before calling this function, ensure that the Hotspot Accelerate function has been initialized.
- The address pointed to by ctx stores a value of the uint32_t type, which is initialized to 0. A valid ctx will be automatically allocated by the relevant Hotspot Accelerate API later.
- If error code 1026800002 is returned, the passed ctx does not comply with relevant specifications, or all valid ctx values have been allocated.

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| uint32_t *ctx | Pointer to the context index. As an output parameter, it returns the allocated context index, which can be used for subsequent termination of hotspot acceleration. |

**Returns**

| Return Value | Description |
| --- | --- |
| int32_t 0 | Success. |
| int32_t 501 | Resource occupied by another thread. |
| int32_t 1026800001 | API not initialized properly. |
| int32_t 1026800002 | Invalid context index. |

#### HMS_LINX_HotspotAccelerateEnd()

```
int32_t HMS_LINX_HotspotAccelerateEnd(uint32_t ctx)
```

**Description**

Stops hotspot acceleration. After this function is called, the system stops the acceleration of hotspot processes and releases related resources.

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| uint32_t ctx | Context index, which must be the same as that used when **HMS_LINX_HotspotAccelerateBegin** is called. |

**Returns**

| Return Value | Description |
| --- | --- |
| int32_t 0 | Success. |
| int32_t 501 | Resource occupied by another thread. |
| int32_t 1026800001 | API not initialized properly. |
| int32_t 1026800002 | Invalid context index. |
