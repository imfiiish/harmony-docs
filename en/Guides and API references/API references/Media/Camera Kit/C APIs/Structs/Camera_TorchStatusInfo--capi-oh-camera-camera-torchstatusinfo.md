---
title: "Camera_TorchStatusInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-torchstatusinfo
fileName: capi-oh-camera-camera-torchstatusinfo
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:35"
---
# Camera_TorchStatusInfo

```
typedef struct Camera_TorchStatusInfo {...} Camera_TorchStatusInfo
```

#### Overview

The struct describes the flashlight status information.

**Since**: 12

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool isTorchAvailable | Whether the flashlight is available. **true** if available, **false** otherwise. |
| bool isTorchActive | Whether the flashlight is activated. **true** if activated, **false** otherwise. |
| float torchLevel | Flashlight level. The value range is [0, 1]. A larger value indicates a greater luminance. |
