---
title: "OH_Camera_PhysicalAperture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-oh-camera-physicalaperture
fileName: capi-oh-camera-oh-camera-physicalaperture
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OH_Camera_PhysicalAperture

```
typedef struct OH_Camera_PhysicalAperture {...} OH_Camera_PhysicalAperture
```

#### Overview

Physical aperture configuration.

**Since**: 24

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_Camera_ZoomRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-oh-camera-zoomrange) zoomRange | Zoom range. |
| float* apertures | Array of supported aperture values. |
| size_t apertureCount | Number of aperture values. |
