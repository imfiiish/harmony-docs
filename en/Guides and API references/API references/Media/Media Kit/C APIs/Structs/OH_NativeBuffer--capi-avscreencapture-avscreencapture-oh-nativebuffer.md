---
title: "OH_NativeBuffer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-avscreencapture-oh-nativebuffer
fileName: capi-avscreencapture-avscreencapture-oh-nativebuffer
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_NativeBuffer

```
typedef struct OH_NativeBuffer OH_NativeBuffer
```

#### Overview

Describes the original data buffer for screen capture. **OH_NativeBuffer** provides the capability of processing the original video data generated during screen capture. It can encapsulate, transmit, and manage the original video data.

It is used to carry the original video frame data obtained in the **AVScreenCapture** scenario. It can be used for secondary processing of screen capture data, such as pixel-level operations on screen capture frame data in video editing apps and encoding and pushing of original streams in live streaming scenarios.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)
