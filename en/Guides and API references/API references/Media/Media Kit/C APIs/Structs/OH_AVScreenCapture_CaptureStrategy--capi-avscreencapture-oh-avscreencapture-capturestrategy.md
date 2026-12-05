---
title: "OH_AVScreenCapture_CaptureStrategy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-avscreencapture-capturestrategy
fileName: capi-avscreencapture-oh-avscreencapture-capturestrategy
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_AVScreenCapture_CaptureStrategy

```
typedef struct OH_AVScreenCapture_CaptureStrategy OH_AVScreenCapture_CaptureStrategy
```

#### Overview

Describes the screen capture strategy configured by using **OH_AVScreenCapture_CaptureStrategy**. This method can be used to configure screen capture behaviors, such as the recording scope, output format, and performance parameters. You can use this method to set screen capture parameters, adjust screen capture quality, and manage screen capture resources.

The screen capture strategy must be set by using the **OH_AVScreenCapture_SetCaptureStrategy** API before screen capture is started. The setting will not take effect after screen capture is started.

You can flexibly configure screen capture behaviors based on service requirements. This method is applicable to scenarios where screen capture strategies need to be customized, improving the applicability and controllability of the screen capture function.

**Since**: 20

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)
