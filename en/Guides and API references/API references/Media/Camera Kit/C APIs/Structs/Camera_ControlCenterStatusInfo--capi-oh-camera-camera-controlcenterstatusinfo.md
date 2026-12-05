---
title: "Camera_ControlCenterStatusInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-controlcenterstatusinfo
fileName: capi-oh-camera-camera-controlcenterstatusinfo
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# Camera_ControlCenterStatusInfo

```
typedef struct Camera_ControlCenterStatusInfo {...} Camera_ControlCenterStatusInfo
```

#### Overview

The struct describes the effect status information of a camera controller.

**Since**: 20

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Camera_ControlCenterEffectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_controlcentereffecttype) effectType | Effect type of the camera controller. |
| bool isActive | Whether the controller is activated. **true** if activated, **false** otherwise. |
