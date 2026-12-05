---
title: "Camera_CaptureStartInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-capturestartinfo
fileName: capi-oh-camera-camera-capturestartinfo
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:37"
---
# Camera_CaptureStartInfo

```
typedef struct Camera_CaptureStartInfo {...} Camera_CaptureStartInfo
```

#### Overview

The struct describes the capture start information.

**Since**: 12

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t captureId | Capture ID. |
| int64_t time | Estimated duration when the sensor captures frames at the bottom layer in a single capture. If **–1** is reported, there is no estimated duration. |
