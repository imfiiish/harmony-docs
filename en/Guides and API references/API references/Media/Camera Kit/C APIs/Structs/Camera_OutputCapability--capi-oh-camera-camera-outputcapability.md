---
title: "Camera_OutputCapability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-outputcapability
fileName: capi-oh-camera-camera-outputcapability
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:06"
---
# Camera_OutputCapability

```
typedef struct Camera_OutputCapability {...} Camera_OutputCapability
```

#### Overview

The struct describes the camera output capability.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Camera_Profile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-profile)** previewProfiles | Double pointer to the list of preview profiles. |
| uint32_t previewProfilesSize | Size of the preview profiles. |
| [Camera_Profile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-profile)** photoProfiles | Double pointer to the list of photo profiles. In the configuration file, **size** is set to the width and height of the camera resolution, not the actual width and height of an output image. |
| uint32_t photoProfilesSize | Size of the photo profiles. |
| [Camera_VideoProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-videoprofile)** videoProfiles | Double pointer to the list of video profiles. |
| uint32_t videoProfilesSize | Size of the video profiles. |
| [Camera_MetadataObjectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_metadataobjecttype)** supportedMetadataObjectTypes | Double pointer to the list of the metadata object types supported. |
| uint32_t metadataProfilesSize | Size of the metadata profiles. |
