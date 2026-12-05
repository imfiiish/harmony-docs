---
title: "OH_AVCodecBufferAttr"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avcodecbufferattr
fileName: capi-core-oh-avcodecbufferattr
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:22"
---
# OH_AVCodecBufferAttr

```
typedef struct OH_AVCodecBufferAttr {...} OH_AVCodecBufferAttr
```

#### Overview

The struct describes the description information about the buffer of an OH_AVCodec instance.

**Since**: 9

**Related module**: [Core](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core)

**Header file**: [native_avbuffer_info.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avbuffer-info-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t pts | Display timestamp of the buffer, in microseconds. |
| int32_t size | Size of data contained in the buffer, in bytes. |
| int32_t offset | Start offset of the valid data in this buffer, in bytes. |
| uint32_t flags | Flags of the buffer. For details, see [OH_AVCodecBufferFlags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avbuffer-info-h#oh_avcodecbufferflags). |
