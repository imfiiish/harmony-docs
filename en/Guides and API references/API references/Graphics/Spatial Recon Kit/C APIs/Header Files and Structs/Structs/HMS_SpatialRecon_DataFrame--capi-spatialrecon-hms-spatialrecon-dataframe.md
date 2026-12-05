---
title: "HMS_SpatialRecon_DataFrame"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatialrecon-hms-spatialrecon-dataframe
fileName: capi-spatialrecon-hms-spatialrecon-dataframe
lang: en
section: "Guides and API references > API references > Graphics > Spatial Recon Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# HMS_SpatialRecon_DataFrame

```
typedef struct HMS_SpatialRecon_DataFrame {...} HMS_SpatialRecon_DataFrame
```

#### Overview

This struct defines the Huawei Mobile Services (HMS) spatial reconstruction data frame, containing the camera intrinsics, pose information, timestamps, and image data used for spatial reconstruction.

**Since:** 6.1.0(23)

**Related module**: [SpatialRecon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatialrecon)

**Header file:** [spatial_recon_interface.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-spatial-recon-interface-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float focalX = 0.0f | Focal length along the X axis, in pixels. |
| float focalY = 0.0f | Focal length along the Y axis, in pixels. |
| float principalX = 0.0f | X-coordinate of the principal point (optical center), in pixels. |
| float principalY = 0.0f | Y-coordinate of the principal point (optical center), in pixels. |
| float distortionCoef[8] | Distortion coefficients [k1, k2, p1, p2, k3, k4, k5, k6]. |
| int32_t imageWidth = 0 | Image width, in pixels. |
| int32_t imageHeight = 0 | Image height, in pixels. |
| float position[3] | Camera position in 3D space, in [x, y, z] format. |
| float rotation[4] | Camera rotation, represented as a quaternion [x, y, z, w]. |
| int64_t timestamp = 0 | Timestamp when a frame is captured, in nanoseconds. |
| uint8_t *imageData = 0 | Pointer to the raw image pixel data. |
| HMS_SpatialReconImageDataFormat format = SPATIAL_RECON_IMAGEDATA_FORMAT_RGB | Format/encoding of image data. |
