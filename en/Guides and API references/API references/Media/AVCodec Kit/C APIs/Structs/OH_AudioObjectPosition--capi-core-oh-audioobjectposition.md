---
title: "OH_AudioObjectPosition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-audioobjectposition
fileName: capi-core-oh-audioobjectposition
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:37"
---
# OH_AudioObjectPosition

```
typedef struct OH_AudioObjectPosition {...} OH_AudioObjectPosition
```

#### Overview

Represents the position of an audio object sound source in 3D space. The position can be represented using Cartesian coordinates or polar coordinates.

**Since**: 26.0.0

**Related module**: [Core](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core)

**File to include:** [native_audio_vivid.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-vivid-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool isCartesian | Whether the object sound source uses Cartesian coordinates. true indicates that Cartesian coordinates are used, and false indicates that the Cartesian coordinate system is not used and the polar coordinate system is used instead. |
| union { [OH_CartesianPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-cartesianposition) cartesian; [OH_PolarPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-polarposition) polar; } pos | Union that contains the position data in Cartesian coordinates or polar coordinates. cartesian: position represented in Cartesian coordinates. polar: position represented in polar coordinates. |
