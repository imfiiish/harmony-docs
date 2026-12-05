---
title: "OH_NativeBuffer_Config"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-config
fileName: capi-oh-nativebuffer-oh-nativebuffer-config
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:42"
---
# OH_NativeBuffer_Config

```
typedef struct {...} OH_NativeBuffer_Config
```

#### Overview

The **OH_NativeBuffer_Config** struct describes the **OH_NativeBuffer** attribute configuration, which is used when you apply for a new **OH_NativeBuffer** instance or query the attributes of an existing instance.

**Since**: 9

**Related module**: [OH_NativeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer)

**Header file**: [native_buffer.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-buffer-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t width | Width, in pixels. |
| int32_t height | Height, in pixels. |
| int32_t format | Pixel format. For details about the available options, see [OH_NativeBuffer_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_format). |
| int32_t usage | Usage of the buffer. For details about the available options, see [OH_NativeBuffer_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-buffer-h#oh_nativebuffer_usage). |
| int32_t stride | Double pointer to the image processing instance created. Stride of the local window buffer, in bytes. **Since**: 10 |
