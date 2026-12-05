---
title: "OH_RecorderInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-recorderinfo
fileName: capi-avscreencapture-oh-recorderinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:40"
---
# OH_RecorderInfo

```
typedef struct OH_RecorderInfo {...} OH_RecorderInfo
```

#### Overview

Describes the recording file information.

This struct is used to store the output information of screen capture files, including the URL, URL length, and format of the recorded file. It is applicable to scenarios where the screen capture output destination and format need to be configured, helping you flexibly specify the storage path and encapsulation format of the recorded file.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *url | URL of the recorded file, which specifies the output directory of the screen capture file. Only the URL format for local files is supported. This parameter must be used together with **urlLen**. |
| uint32_t urlLen | Length of the URL of the recorded file, in bytes, indicating the length of the character string specified by the **url** parameter (excluding the terminating null character). This parameter must be used together with the **url** parameter. If they do not match, recording exceptions may occur. |
| [OH_ContainerFormatType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_containerformattype) fileFormat | Container encapsulation format of the recorded file, which specifies the encapsulation format of the screen capture output file. The options are **CFT_MPEG_4A** (M4A, applicable to audio only recording) and **CFT_MPEG_4** (MP4, applicable to audio and video recording). For details, see [OH_ContainerFormatType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_containerformattype). |
