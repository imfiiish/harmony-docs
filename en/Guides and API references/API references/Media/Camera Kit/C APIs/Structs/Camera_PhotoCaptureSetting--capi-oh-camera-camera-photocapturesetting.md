---
title: "Camera_PhotoCaptureSetting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesetting
fileName: capi-oh-camera-camera-photocapturesetting
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:25"
---
# Camera_PhotoCaptureSetting

```
typedef struct Camera_PhotoCaptureSetting {...} Camera_PhotoCaptureSetting
```

#### Overview

The struct describes the parameters related to photo capture.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Camera_QualityLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_qualitylevel) quality | Quality of the photo. |
| [Camera_ImageRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_imagerotation) rotation | Rotation angle. |
| [Camera_Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-location)* location | Pointer to the location where the photo is taken. |
| bool mirror | Whether mirroring is enabled. **true** if enabled, **false** otherwise. The default value is **false**. |
