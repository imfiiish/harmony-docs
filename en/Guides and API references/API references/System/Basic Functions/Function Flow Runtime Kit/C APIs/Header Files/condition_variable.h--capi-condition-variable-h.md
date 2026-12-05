---
title: "condition_variable.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h
fileName: capi-condition-variable-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:17"
---
# condition_variable.h

#### Overview

The **condition_variable.h** file declares the condition variable APIs in C.

**File to include**: <ffrt/condition_variable.h>

**Library**: libffrt.z.so

**System capability**: SystemCapability.Resourceschedule.Ffrt.Core

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

#### Summary

#### Function

| Name | Description |
| --- | --- |
| [FFRT_C_API int ffrt_cond_init(ffrt_cond_t* cond, const ffrt_condattr_t* attr)](#ffrt_cond_init) | Initializes a condition variable. When the condition variable is no longer used, it must be destroyed by [ffrt_cond_destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_destroy). |
| [FFRT_C_API int ffrt_cond_signal(ffrt_cond_t* cond)](#ffrt_cond_signal) | Wakes up at least one thread blocked on the condition variable. |
| [FFRT_C_API int ffrt_cond_broadcast(ffrt_cond_t* cond)](#ffrt_cond_broadcast) | Wakes up all threads currently blocked on the condition variable. |
| [FFRT_C_API int ffrt_cond_wait(ffrt_cond_t* cond, ffrt_mutex_t* mutex)](#ffrt_cond_wait) | Blocks the calling thread on the condition variable. The calling thread must hold the mutex when entering. During blocking, the mutex is atomically released and reacquired before the function returns, so that the caller regains ownership of the mutex upon wakeup. The thread is woken up by another thread calling [ffrt_cond_signal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_signal) or [ffrt_cond_broadcast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_broadcast). The caller must recheck the predicate after wakeup to guard against spurious wakeup. |
| [FFRT_C_API int ffrt_cond_timedwait(ffrt_cond_t* cond, ffrt_mutex_t* mutex, const struct timespec* time_point)](#ffrt_cond_timedwait) | Blocks the calling thread until the given time point. If [ffrt_cond_signal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_signal) or [ffrt_cond_broadcast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_broadcast) is not called to wake up the thread before time_point is reached, the thread is woken up automatically. |
| [FFRT_C_API int ffrt_cond_destroy(ffrt_cond_t* cond)](#ffrt_cond_destroy) | Destroys a condition variable. The condition variable must have been initialized by [ffrt_cond_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_init) and must not be referenced by any thread when this API is called. |

#### Function Description

#### ffrt_cond_init()

```
FFRT_C_API int ffrt_cond_init(ffrt_cond_t* cond, const ffrt_condattr_t* attr)
```

**Description**

Initializes a condition variable. When the condition variable is no longer used, it must be destroyed by [ffrt_cond_destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_destroy).

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_cond_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t)* cond | Pointer to the condition variable. |
| [const ffrt_condattr_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-condattr-t)* attr | Pointer to the condition variable attribute. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the condition variable is initialized successfully. Returns **ffrt_error_inval** otherwise. |

#### ffrt_cond_signal()

```
FFRT_C_API int ffrt_cond_signal(ffrt_cond_t* cond)
```

**Description**

Wakes up at least one thread blocked on the condition variable.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_cond_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t)* cond | Pointer to the condition variable. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** when the thread is woken up. Returns **ffrt_error_inval** otherwise. |

**Reference**

[ffrt_cond_wait](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_wait)

#### ffrt_cond_broadcast()

```
FFRT_C_API int ffrt_cond_broadcast(ffrt_cond_t* cond)
```

**Description**

Wakes up at least one thread blocked on the condition variable.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_cond_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t)* cond | Pointer to the condition variable. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** when the thread is woken up. Returns **ffrt_error_inval** otherwise. |

**Reference**

[ffrt_cond_wait](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_wait)

#### ffrt_cond_wait()

```
FFRT_C_API int ffrt_cond_wait(ffrt_cond_t* cond, ffrt_mutex_t* mutex)
```

**Description**

Blocks the calling thread on the condition variable. The calling thread must hold the mutex when entering. During blocking, the mutex is atomically released and reacquired before the function returns, so that the caller regains ownership of the mutex upon wakeup. The thread is woken up by another thread calling [ffrt_cond_signal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_signal) or [ffrt_cond_broadcast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_broadcast). The caller must recheck the predicate after wakeup to guard against spurious wakeup.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_cond_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t)* cond | Pointer to the condition variable. |
| [ffrt_mutex_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t)* mutex | Pointer to the mutex held by the calling thread. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the thread is successfully woken up after being blocked. Returns **ffrt_error_inval** otherwise. |

**Reference**

[ffrt_cond_timedwait](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_timedwait)

[ffrt_cond_signal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_signal)

[ffrt_cond_broadcast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_broadcast)

#### ffrt_cond_timedwait()

```
FFRT_C_API int ffrt_cond_timedwait(ffrt_cond_t* cond, ffrt_mutex_t* mutex, const struct timespec* time_point)
```

**Description**

Blocks the calling thread until the given time point. If [ffrt_cond_signal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_signal) or [ffrt_cond_broadcast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_broadcast) is not called to wake up the thread before time_point is reached, the thread is woken up automatically.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_cond_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t)* cond | Pointer to the condition variable. |
| [ffrt_mutex_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t)* mutex | Pointer to the mutex. |
| const struct timespec* time_point | Absolute time point at which the wait expires. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** when it is successfully woken up after being blocked; Returns ffrt_error_timedout when it is not woken up and the time_point expires; Returns **ffrt_error_inval** if any of cond, mutex, or time_point is null. |

**Reference**

[ffrt_cond_wait](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_wait)

[ffrt_cond_signal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_signal)

[ffrt_cond_broadcast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_broadcast)

#### ffrt_cond_destroy()

```
FFRT_C_API int ffrt_cond_destroy(ffrt_cond_t* cond)
```

**Description**

Destroys a condition variable. The condition variable must have been initialized by [ffrt_cond_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h#ffrt_cond_init) and must not be referenced by any thread when this API is called.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_cond_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t)* cond | Pointer to the condition variable. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the condition variable is destroyed successfully. Returns **ffrt_error_inval** otherwise. |
