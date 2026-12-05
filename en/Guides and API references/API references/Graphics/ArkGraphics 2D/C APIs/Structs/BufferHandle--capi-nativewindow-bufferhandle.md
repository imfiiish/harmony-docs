---
title: "BufferHandle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow-bufferhandle
fileName: capi-nativewindow-bufferhandle
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:47"
---
# BufferHandle

```
typedef struct {...} BufferHandle
```

#### Overview

Describes the buffer handle, which is used to transfer and obtain buffer information. The handle contains the file descriptor, size, format, usage, virtual address, shared memory key, physical address, and custom data of the buffer.

**Since**: 8

**Related module**: [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow)

**Header file**: [buffer_handle.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-handle-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t fd | File descriptor of the buffer. The value **-1** means that the buffer is not supported. |
| int32_t width | Width of the buffer memory, in pixels. |
| int32_t stride | Stride of the buffer memory, in bytes. |
| int32_t height | Height of the buffer memory, in pixels. |
| int32_t size | Size of the buffer memory, in bytes. |
| int32_t format | Format of the buffer memory. For details about the available options, see [OH_NativeBuffer_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_format). |
| uint64_t usage | Purpose of the buffer memory, represented by bit flags. For details about the values, see [OH_NativeBuffer_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-buffer-h#oh_nativebuffer_usage). |
| void* virAddr | Virtual address of the buffer memory. |
| int32_t key | Shared memory key of the buffer memory. |
| uint64_t phyAddr | Physical address of the buffer memory. |
| uint32_t reserveFds | Number of file descriptors for extra data. |
| uint32_t reserveInts | Number of integer values for extra data. |
| int32_t reserve[0] | Extra data. |
