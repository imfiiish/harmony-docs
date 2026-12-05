---
title: "OH_PolarPosition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-polarposition
fileName: capi-core-oh-polarposition
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:35"
---
# OH_PolarPosition

```
typedef struct OH_PolarPosition {...} OH_PolarPosition
```

#### Overview

Represents a position in the polar coordinate system (also known as the spherical coordinate system). The polar coordinate system uses azimuth, elevation, and distance to define the position of an object sound source in 3D space.

**Since**: 26.0.0

**Related module**: [Core](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core)

**File to include:** [native_audio_vivid.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-vivid-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float azimuth | Azimuth of the object sound source position in the polar coordinate system. Value range is [-180.0, 180.0], where 0.0 indicates directly ahead, 90.0 indicates left, -90.0 indicates right, and -180.0 or 180.0 indicates directly behind. |
| float elevation | Elevation of the object sound source position in the polar coordinate system. Value range is [-90.0, 90.0], where 0.0 indicates horizontal, 90.0 indicates directly above, and -90.0 indicates directly below. |
| float distance | Normalized distance of the object sound source position in the polar coordinate system. Value range is [0.0, 1.0]. |
