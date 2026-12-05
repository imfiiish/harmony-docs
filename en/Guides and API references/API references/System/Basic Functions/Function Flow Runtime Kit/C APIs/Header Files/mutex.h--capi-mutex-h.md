---
title: "mutex.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h
fileName: capi-mutex-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:24"
---
# mutex.h

#### Overview

Declares the C APIs of mutex, which are used to provide mutually exclusive access between concurrent tasks and protect shared resources from race conditions.

**File to include**: <ffrt/mutex.h>

**Library**: libffrt.z.so

**System capability**: SystemCapability.Resourceschedule.Ffrt.Core

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

#### Summary

#### Function

| Name | Description |
| --- | --- |
| [FFRT_C_API int ffrt_mutexattr_init(ffrt_mutexattr_t* attr)](#ffrt_mutexattr_init) | Initializes the mutex attribute. After successful initialization, the mutex attribute is set to the default value. When the mutex attribute is no longer used, it must be destroyed by [ffrt_mutexattr_destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutexattr_destroy). |
| [FFRT_C_API int ffrt_mutexattr_settype(ffrt_mutexattr_t* attr, int type)](#ffrt_mutexattr_settype) | Sets the type of the mutex attribute. The type can be **ffrt_mutex_normal** (normal mutex) or **ffrt_mutex_recursive** (recursive mutex, which allows the same task to acquire the lock multiple times). |
| [FFRT_C_API int ffrt_mutexattr_gettype(ffrt_mutexattr_t* attr, int* type)](#ffrt_mutexattr_gettype) | Obtains the type of the mutex attribute. After the call succeeds, the type value is returned through the output parameter **type**. |
| [FFRT_C_API int ffrt_mutexattr_destroy(ffrt_mutexattr_t* attr)](#ffrt_mutexattr_destroy) | Destroys the mutex attribute. The mutex attribute must have been initialized by [ffrt_mutexattr_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutexattr_init). |
| [FFRT_C_API int ffrt_mutex_init(ffrt_mutex_t* mutex, const ffrt_mutexattr_t* attr)](#ffrt_mutex_init) | Initializes the mutex. When the mutex is no longer used, it must be destroyed by [ffrt_mutex_destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_destroy). Pass the configured mutex attribute through **attr**, or pass a null pointer to use the default value. |
| [FFRT_C_API int ffrt_mutex_lock(ffrt_mutex_t* mutex)](#ffrt_mutex_lock) | Locks the mutex. If the mutex is already held by another thread, the current thread is blocked until the mutex becomes available. On success, the calling thread holds the mutex until it is released by [ffrt_mutex_unlock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_unlock). |
| [FFRT_C_API int ffrt_mutex_unlock(ffrt_mutex_t* mutex)](#ffrt_mutex_unlock) | Unlocks the mutex. The calling thread must hold the mutex, and the lock must have been acquired by [ffrt_mutex_lock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_lock) or [ffrt_mutex_trylock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_trylock). |
| [FFRT_C_API int ffrt_mutex_trylock(ffrt_mutex_t* mutex)](#ffrt_mutex_trylock) | Tries to lock the mutex. This API is a non-blocking operation: if the mutex is already held by another thread, an error code is returned immediately. On success, the calling thread holds the mutex until it is released by [ffrt_mutex_unlock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_unlock). |
| [FFRT_C_API int ffrt_mutex_destroy(ffrt_mutex_t* mutex)](#ffrt_mutex_destroy) | Destroys the mutex. After the call succeeds, the resources occupied by the mutex are released, and the mutex object can no longer be used. The mutex must have been initialized by [ffrt_mutex_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_init), and it must not be held by any thread when this API is called. |

#### Function Description

#### ffrt_mutexattr_init()

```
FFRT_C_API int ffrt_mutexattr_init(ffrt_mutexattr_t* attr)
```

**Description**

Initializes the mutex attribute. After successful initialization, the mutex attribute is set to the default value. When the mutex attribute is no longer used, it must be destroyed by [ffrt_mutexattr_destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutexattr_destroy).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutexattr_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutexattr-t)* attr | Pointer to the mutex attribute. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the mutex attribute is initialized successfully. Returns **ffrt_error_inval** otherwise. |

#### ffrt_mutexattr_settype()

```
FFRT_C_API int ffrt_mutexattr_settype(ffrt_mutexattr_t* attr, int type)
```

**Description**

Sets the type of the mutex attribute. The type can be **ffrt_mutex_normal** (normal mutex) or **ffrt_mutex_recursive** (recursive mutex, which allows the same task to acquire the lock multiple times).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutexattr_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutexattr-t)* attr | Pointer to the mutex attribute. |
| int type | Mutex type, which can be **ffrt_mutex_normal**, **ffrt_mutex_recursive**, or **ffrt_mutex_default** (equivalent to **ffrt_mutex_normal**). |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the mutex attribute type is set successfully. Returns **ffrt_error_inval** if attr is a null pointer, or the mutex attribute type is neither **ffrt_mutex_normal** nor **ffrt_mutex_recursive**. |

**Reference**

[ffrt_mutex_type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#ffrt_mutex_type)

#### ffrt_mutexattr_gettype()

```
FFRT_C_API int ffrt_mutexattr_gettype(ffrt_mutexattr_t* attr, int* type)
```

**Description**

Obtains the type of the mutex attribute. After the call succeeds, the type value is returned through the output parameter **type**.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutexattr_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutexattr-t)* attr | Pointer to the mutex attribute. |
| int* type | Pointer to the mutex type, which is used to receive the obtained type value (**ffrt_mutex_normal** or **ffrt_mutex_recursive**). |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** when the mutex attribute type is obtained successfully. Returns **ffrt_error_inval** if **attr** or **type** is a null pointer. |

#### ffrt_mutexattr_destroy()

```
FFRT_C_API int ffrt_mutexattr_destroy(ffrt_mutexattr_t* attr)
```

**Description**

Destroys the mutex attribute. The mutex attribute must have been initialized by [ffrt_mutexattr_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutexattr_init).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutexattr_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutexattr-t)* attr | Pointer to the mutex attribute. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the mutex attribute is destroyed successfully. Returns **ffrt_error_inval** otherwise. |

#### ffrt_mutex_init()

```
FFRT_C_API int ffrt_mutex_init(ffrt_mutex_t* mutex, const ffrt_mutexattr_t* attr)
```

**Description**

Initializes the mutex. When the mutex is no longer used, it must be destroyed by [ffrt_mutex_destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_destroy). Pass the configured mutex attribute through **attr**, or pass a null pointer to use the default value.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutex_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t)* mutex | Pointer to the mutex. |
| [const ffrt_mutexattr_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutexattr-t)* attr | Pointer to the mutex attribute, or pass a null pointer to use the default value. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the mutex is initialized successfully. Returns **ffrt_error_inval** is **mutex** is null, or when **attr** is not null but does not specify a valid mutex type. |

#### ffrt_mutex_lock()

```
FFRT_C_API int ffrt_mutex_lock(ffrt_mutex_t* mutex)
```

**Description**

Locks the mutex. If the mutex is already held by another thread, the current thread is blocked until the mutex becomes available. On success, the calling thread holds the mutex until it is released by [ffrt_mutex_unlock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_unlock).

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutex_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t)* mutex | Pointer to the mutex. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the mutex is locked successfully. Returns **ffrt_error_inval** otherwise. |

**Reference**

[ffrt_mutex_trylock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_trylock)

#### ffrt_mutex_unlock()

```
FFRT_C_API int ffrt_mutex_unlock(ffrt_mutex_t* mutex)
```

**Description**

Unlocks the mutex. The calling thread must hold the mutex, and the lock must have been acquired by [ffrt_mutex_lock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_lock) or [ffrt_mutex_trylock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_trylock).

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutex_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t)* mutex | Pointer to the mutex. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the mutex is unlocked successfully. Returns **ffrt_error_inval** otherwise. |

#### ffrt_mutex_trylock()

```
FFRT_C_API int ffrt_mutex_trylock(ffrt_mutex_t* mutex)
```

**Description**

Tries to lock the mutex. This API is a non-blocking operation: if the mutex is already held by another thread, an error code is returned immediately. On success, the calling thread holds the mutex until it is released by [ffrt_mutex_unlock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_unlock).

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutex_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t)* mutex | Pointer to the mutex. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** when the mutex is locked successfully. otherwise returns **ffrt_error_inval** or ffrt_error_busy. |

**Reference**

[ffrt_mutex_lock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_lock)

#### ffrt_mutex_destroy()

```
FFRT_C_API int ffrt_mutex_destroy(ffrt_mutex_t* mutex)
```

**Description**

Destroys the mutex. After the call succeeds, the resources occupied by the mutex are released, and the mutex object can no longer be used. The mutex must have been initialized by [ffrt_mutex_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutex_init), and it must not be held by any thread when this API is called.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_mutex_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t)* mutex | Pointer to the mutex. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **ffrt_success** if the mutex is destroyed successfully. Returns **ffrt_error_inval** otherwise. |
