---
title: "OH_VideoEncInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-videoencinfo
fileName: capi-avscreencapture-oh-videoencinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:39"
---
# OH_VideoEncInfo

```
typedef struct OH_VideoEncInfo {...} OH_VideoEncInfo
```

#### Overview

Describes the video encoding information.

This struct is used to configure the video encoding parameters of screen capture, including the encoding format, bitrate, and frame rate. **videoCodec** specifies the encoding format (such as H.264 and H.265). **videoBitrate** affects the video definition and file size. **videoFrameRate** affects the video smoothness. Generally, these parameters are set before the screen capture API is called.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_VideoCodecFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_videocodecformat) videoCodec | Video encoding format. The encoding format affects the video compression efficiency and compatibility. For details about the formats, see [OH_VideoCodecFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_videocodecformat). |
| int32_t videoBitrate | Bitrate for video encoding, in bit/s. The value range depends on the encoding format and actual requirements. The default value is **10000000**. A larger value indicates better image quality but a larger file size. |
| int32_t videoFrameRate | Frame rate for video encoding, in frames per second (FPS). The value ranges from 15 to 60. |
