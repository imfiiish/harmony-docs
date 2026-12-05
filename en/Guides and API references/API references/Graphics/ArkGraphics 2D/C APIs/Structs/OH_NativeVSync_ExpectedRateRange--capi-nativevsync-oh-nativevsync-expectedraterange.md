---
title: "OH_NativeVSync_ExpectedRateRange"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativevsync-oh-nativevsync-expectedraterange
fileName: capi-nativevsync-oh-nativevsync-expectedraterange
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:47"
---
# OH_NativeVSync_ExpectedRateRange

```
typedef struct {...} OH_NativeVSync_ExpectedRateRange
```

#### Overview

Provides the expected frame rate range.

**Since**: 20

**Related module**: [NativeVsync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativevsync)

**Header file**: [native_vsync.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-vsync-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t min | Minimum frame rate. |
| int32_t max | Maximum frame rate. |
| int32_t expected | Expected frame rate. |

#### Member Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_NativeVSync_FrameCallback)(long long timestamp, void *data)](#oh_nativevsync_framecallback) | OH_NativeVSync_FrameCallback() | Defines the pointer to a VSync callback function. **Since**: 9 **System capability**: SystemCapability.Graphic.Graphic2D.NativeVsync |

#### Member Function Description

#### OH_NativeVSync_FrameCallback()

```
typedef void (*OH_NativeVSync_FrameCallback)(long long timestamp, void *data)
```

**Item**

Defines the pointer to a VSync callback function.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeVsync

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| long long timestamp | System timestamp obtained by VSync using **CLOCK_MONOTONIC**, in nanoseconds. |
| void *data | Pointer to user-defined data. |
