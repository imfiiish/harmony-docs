---
title: "OH_AudioSuite_SpaceRenderRotationParams"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiosuite-spacerenderrotationparams
fileName: capi-ohaudiosuite-oh-audiosuite-spacerenderrotationparams
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# OH_AudioSuite_SpaceRenderRotationParams

```
typedef struct OH_AudioSuite_SpaceRenderRotationParams {...} OH_AudioSuite_SpaceRenderRotationParams
```

#### Overview

Defines the configuration parameters of the spatial rendering effect node in rotation mode.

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
| int32_t surroundTime | Single-cycle rotation time. The value range is [2, 40], in seconds. |
| [OH_AudioSuite_SurroundDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audiosuite_surrounddirection) surroundDirection | Surround direction. 0 indicates counterclockwise rotation, and 1 indicates clockwise rotation. |
