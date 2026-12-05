---
title: "OH_AudioSuite_SpaceRenderPositionParams"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiosuite-spacerenderpositionparams
fileName: capi-ohaudiosuite-oh-audiosuite-spacerenderpositionparams
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:42"
---
# OH_AudioSuite_SpaceRenderPositionParams

```
typedef struct OH_AudioSuite_SpaceRenderPositionParams {...} OH_AudioSuite_SpaceRenderPositionParams
```

#### Overview

Defines configuration parameters for the fixed positioning mode of effect nodes in 3D spatial rendering.

Left-handed coordinate system: Extend your left hand and form an "L" shape with your thumb and index finger. Point your thumb to the right, index finger upward, and the remaining fingers forward. This forms a 3D left-handed coordinate system, where the thumb, index finger, and remaining fingers represent the positive directions of the x-axis, y-axis, and z-axis, respectively.

**Since**: 23

**Related module**: [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite)

**Header file**: [native_audio_suite_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float x | X coordinate in the space. The value range is [-5.0, 5.0], in meters. |
| float y | Y coordinate in the space. The value range is [-5.0, 5.0], in meters. |
| float z | Z coordinate in the space. The value range is [-5.0, 5.0], in meters. |
