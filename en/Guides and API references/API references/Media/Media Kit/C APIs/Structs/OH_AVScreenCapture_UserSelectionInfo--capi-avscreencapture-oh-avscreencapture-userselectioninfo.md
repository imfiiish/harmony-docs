---
title: "OH_AVScreenCapture_UserSelectionInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-avscreencapture-userselectioninfo
fileName: capi-avscreencapture-oh-avscreencapture-userselectioninfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:42"
---
# OH_AVScreenCapture_UserSelectionInfo

```
typedef struct OH_AVScreenCapture_UserSelectionInfo OH_AVScreenCapture_UserSelectionInfo
```

#### Overview

Describes the parameters selected by the user on the authorization UI (selection UI) by using **OH_AVScreenCapture_UserSelectionInfo**, such as the capture type and capture window. For example, in a screen capture app, after the user selects parameters such as the recording area and audio source, the app can use this struct to obtain the user's selection result.

This struct is used to carry the user's selection result in the screen capture authorization process. You can use this struct to read the user's authorization selection information after the authorization is complete. This struct is applicable to scenarios where an app needs to configure screen capture behavior based on the user's authorization selection, helping you flexibly adapt to users' screen capture preferences.

**Since**: 20

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)
