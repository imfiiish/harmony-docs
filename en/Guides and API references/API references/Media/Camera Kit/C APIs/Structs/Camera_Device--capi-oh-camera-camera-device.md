---
title: "Camera_Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-device
fileName: capi-oh-camera-camera-device
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:12"
---
# Camera_Device

```
typedef struct Camera_Device {...} Camera_Device
```

#### Overview

The struct describes the camera device.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* cameraId | Pointer to the camera ID. |
| [Camera_Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_position) cameraPosition | Camera position. |
| [Camera_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_type) cameraType | Camera type. |
| [Camera_Connection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_connection) connectionType | Camera connection type. |
