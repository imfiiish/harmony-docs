---
title: "Camera_FoldStatusInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-foldstatusinfo
fileName: capi-oh-camera-camera-foldstatusinfo
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:40"
---
# Camera_FoldStatusInfo

```
typedef struct Camera_FoldStatusInfo {...} Camera_FoldStatusInfo
```

#### Overview

The struct describes the fold status information of the camera.

**Since**: 13

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Camera_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-device)** supportedCameras | Double pointer to the camera list. |
| uint32_t cameraSize | Number of cameras in the list. |
| [Camera_FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_foldstatus) foldStatus | Current fold status. |
