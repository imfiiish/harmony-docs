---
title: "Camera_MetadataObject"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-metadataobject
fileName: capi-oh-camera-camera-metadataobject
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:33"
---
# Camera_MetadataObject

```
typedef struct Camera_MetadataObject {...} Camera_MetadataObject
```

#### Overview

The struct describes the camera metadata.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Camera_MetadataObjectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_metadataobjecttype) type | Type of the metadata object. |
| int64_t timestamp | Timestamp of the metadata object, in nanoseconds (ns). |
| [Camera_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-rect)* boundingBox | Pointer to the axis aligned bounding box of the metadata object. |
