---
title: "loop.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h
fileName: capi-loop-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:20"
---
# loop.h

#### Overview

Declares the C APIs of the event loop.

**File to include**: <ffrt/loop.h>

**Library**: libffrt.z.so

**System capability**: SystemCapability.Resourceschedule.Ffrt.Core

**Since**: 12

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) | Loop handle used to identify different loops. |

#### Function

| Name | Description |
| --- | --- |
| [FFRT_C_API ffrt_loop_t ffrt_loop_create(ffrt_queue_t queue)](#ffrt_loop_create) | Creates a loop on the specified queue to run an event loop. |
| [FFRT_C_API int ffrt_loop_destroy(ffrt_loop_t loop)](#ffrt_loop_destroy) | Destroys a loop. Calling this API releases the resources associated with the loop. |
| [FFRT_C_API int ffrt_loop_run(ffrt_loop_t loop)](#ffrt_loop_run) | Starts a loop iteration. This function exclusively occupies the calling thread and runs the event loop synchronously on the current calling thread until [ffrt_loop_stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_stop) is called. |
| [FFRT_C_API void ffrt_loop_stop(ffrt_loop_t loop)](#ffrt_loop_stop) | Stops the loop. After this API is called, the thread running [ffrt_loop_run](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_run) stops the loop and returns. |
| [FFRT_C_API int ffrt_loop_epoll_ctl(ffrt_loop_t loop, int op, int fd, uint32_t events, void *data, ffrt_poller_cb cb)](#ffrt_loop_epoll_ctl) | Controls the epoll file descriptor on the ffrt loop. Adds, modifies, or removes the events to listen for on the target file descriptor. |
| [FFRT_C_API ffrt_timer_t ffrt_loop_timer_start(ffrt_loop_t loop, uint64_t timeout, void* data, ffrt_timer_cb cb, bool repeat)](#ffrt_loop_timer_start) | Starts a timer on the ffrt loop. The callback is invoked after the timeout. If **repeat** is **true**, the timer is triggered periodically. |
| [FFRT_C_API int ffrt_loop_timer_stop(ffrt_loop_t loop, ffrt_timer_t handle)](#ffrt_loop_timer_stop) | Stops a timer on the ffrt loop. After this API is called, the timer is no longer triggered. |

#### Function Description

#### ffrt_loop_create()

```
FFRT_C_API ffrt_loop_t ffrt_loop_create(ffrt_queue_t queue)
```

**Description**

Creates a loop on the specified queue to run an event loop.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_queue_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-queue-t) queue | Queue. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) | Returns a non-null loop handle if the loop is created successfully. Returns a null pointer otherwise. |

#### ffrt_loop_destroy()

```
FFRT_C_API int ffrt_loop_destroy(ffrt_loop_t loop)
```

**Description**

Destroys a loop. Calling this API releases the resources associated with the loop.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) loop | Loop handle. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **0** if the loop is destroyed successfully. Returns** -1** otherwise. |

#### ffrt_loop_run()

```
FFRT_C_API int ffrt_loop_run(ffrt_loop_t loop)
```

**Description**

Starts a loop iteration. This function exclusively occupies the calling thread and runs the event loop synchronously on the current calling thread until [ffrt_loop_stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_stop) is called.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) loop | Loop handle. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **0** if the loop runs successfully Returns** -1** otherwise. |

**Reference**

[ffrt_loop_stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_stop)

#### ffrt_loop_stop()

```
FFRT_C_API void ffrt_loop_stop(ffrt_loop_t loop)
```

**Description**

Stops the loop. After this API is called, the thread running [ffrt_loop_run](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_run) stops the loop and returns.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) loop | Loop handle. |

**Reference**

[ffrt_loop_run](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_run)

#### ffrt_loop_epoll_ctl()

```
FFRT_C_API int ffrt_loop_epoll_ctl(ffrt_loop_t loop, int op, int fd, uint32_t events, void *data, ffrt_poller_cb cb)
```

**Description**

Controls the epoll file descriptor on the ffrt loop. Adds, modifies, or removes the events to listen for on the target file descriptor.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) loop | Loop handle. |
| int op | Type of the operation to perform on the target file descriptor, such as add, modify, or delete. |
| int fd | Target file descriptor on which the operation is performed. |
| uint32_t events | Type of the events to listen for (for example, readable or writable). Bitwise OR combination is supported. |
| void *data | Pointer to the user data passed to cb. |
| [ffrt_poller_cb](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#ffrt_poller_cb) cb | Callback invoked when the target fd is polled. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **0** if the operation is successful. Returns **-1** otherwise. |

#### ffrt_loop_timer_start()

```
FFRT_C_API ffrt_timer_t ffrt_loop_timer_start(ffrt_loop_t loop, uint64_t timeout, void* data, ffrt_timer_cb cb, bool repeat)
```

**Description**

Starts a timer on the ffrt loop. The callback is invoked after the timeout. If **repeat** is **true**, the timer is triggered periodically.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) loop | Loop handle. |
| uint64_t timeout | Timeout duration, in milliseconds. The value ranges from 0 to +∞. |
| void* data | Pointer to the user data passed to cb. |
| [ffrt_timer_cb](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#ffrt_timer_cb) cb | User callback executed after the timeout. |
| bool repeat | Whether to repeat the timer. The value **true** indicates repeating the timer, and **false** indicates execution only once. |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API [ffrt_timer_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#variables) | Timer handle. If **loop** or **cb** is null, **-1** is returned. |

**Reference**

[ffrt_loop_timer_stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_timer_stop)

#### ffrt_loop_timer_stop()

```
FFRT_C_API int ffrt_loop_timer_stop(ffrt_loop_t loop, ffrt_timer_t handle)
```

**Description**

Stops a timer on the ffrt loop. After this API is called, the timer is no longer triggered.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ffrt_loop_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-loop-t) loop | Loop handle. |
| [ffrt_timer_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#variables) handle | Timer handle, returned by [ffrt_loop_timer_start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_timer_start). |

**Returns**

| Type | Description |
| --- | --- |
| FFRT_C_API int | Returns **0** if the operation is successful. Returns **-1** otherwise. |

**Reference**

[ffrt_loop_timer_start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h#ffrt_loop_timer_start)
