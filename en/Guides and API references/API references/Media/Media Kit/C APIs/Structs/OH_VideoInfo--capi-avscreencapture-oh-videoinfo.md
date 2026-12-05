---
title: "OH_VideoInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-videoinfo
fileName: capi-avscreencapture-oh-videoinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:40"
---
# OH_VideoInfo

```
typedef struct OH_VideoInfo {...} OH_VideoInfo
```

#### Overview

Describes the video information.

This struct is used to configure the video capture parameters (such as the resolution and capture format) and encoding parameters during screen capture. It is applicable to scenarios where the screen capture video output parameters need to be customized. After configuring related parameters based on actual requirements, you can use this struct when calling screen capture APIs.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_VideoCaptureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-videocaptureinfo) videoCapInfo | Video capture information, which is used to configure parameters such as the video capture area and resolution during screen capture. |
| [OH_VideoEncInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-videoencinfo) videoEncInfo | Video encoding parameters, which are used to configure the encoding format, bitrate, and frame rate of the screen capture output. Different encoding configurations have different image quality, file size, and encoding efficiency of the output video. |
