---
title: "sleep.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-sleep-h
fileName: capi-sleep-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:32"
---
# sleep.h

#### Overview

Declares the C interfaces of [ffrt_usleep](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-sleep-h#ffrt_usleep) and [ffrt_yield](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-sleep-h#ffrt_yield).

**File to include**: <ffrt/sleep.h>

**Library**: libffrt.z.so

**System capability**: SystemCapability.Resourceschedule.Ffrt.Core

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

#### Summary

#### Function

| Name | Description |
| --- | --- |
| [FFRT_C_API int ffrt_usleep(uint64_t usec)](#ffrt_usleep) | Suspends the calling thread for a specified duration. If **usec** exceeds the maximum supported value, it is truncated to the maximum value. |
| [FFRT_C_API void ffrt_yield(void)](#ffrt_yield) | Yields control to other tasks so that they have a chance to be executed. |

#### Function Description

#### ffrt_usleep()

```
FFRT_C_API int ffrt_usleep(uint64_t usec)
```

**Description**

Suspends the calling thread for a specified duration. If **usec** exceeds the maximum supported value, it is truncated to the maximum value.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| uint64_t usec | Duration for which the calling thread is suspended, in microseconds. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | ffrt_success. The function never fails. |

#### ffrt_yield()

```
FFRT_C_API void ffrt_yield(void)
```

**Description**

Yields control to other tasks so that they have a chance to be executed.

**Since**: 10
