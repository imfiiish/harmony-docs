---
title: "DDK_Ashmem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-baseddk-ddk-ashmem
fileName: capi-baseddk-ddk-ashmem
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:17"
---
# DDK_Ashmem

```
typedef struct DDK_Ashmem {...} DDK_Ashmem
```

#### Overview

Defines the shared memory created by calling [OH_DDK_CreateAshmem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ddk-api-h#oh_ddk_createashmem). The buffer of the shared memory provides better performance and is applicable to scenarios that require high-performance data sharing, such as efficient sharing of a large amount of data between multiple modules and fast data exchange between drivers and apps.

**Since**: 12

**Related module**: [Ddk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-baseddk)

**Header file:** [ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t ashmemFd | File descriptor of the **Ashmem** object. |
| const uint8_t* address | Buffer address. |
| const uint32_t size | Buffer size. |
| uint32_t offset | Offset of the used buffer. The default value is **0**, indicating that there is no offset and the buffer starts from the address specified by **address**. The sum of **offset** and **bufferLength** cannot exceed **size**. Otherwise, out-of-bounds access occurs. |
| uint32_t bufferLength | Length of the used buffer. By default, the value is equal to **size** (indicating that the entire buffer is used). The sum of **offset** and **bufferLength** cannot be greater than **size**. Otherwise, out-of-bounds access occurs. |
| uint32_t transferredLength | Length of the transferred data, in bytes. This value is updated by the API after data transfer is complete. |
