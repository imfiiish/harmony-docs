---
title: "Camera_DeviceQueryInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-devicequeryinfo
fileName: capi-oh-camera-camera-devicequeryinfo
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:14"
---
# Camera_DeviceQueryInfo

```
typedef struct Camera_DeviceQueryInfo {...} Camera_DeviceQueryInfo
```

#### Overview

Camera device query information.

**Since**: 23

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| Camera_Type* cameraType | List of camera types. |
| uint32_t cameraTypeSize | Size of the camera type list. |
| [Camera_Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_position) cameraPosition | Camera position. |
| [Camera_Connection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_connection) connectionType | Camera connection type. |
