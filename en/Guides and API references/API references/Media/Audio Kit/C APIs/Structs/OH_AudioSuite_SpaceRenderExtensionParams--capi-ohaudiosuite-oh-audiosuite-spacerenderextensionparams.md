---
title: "OH_AudioSuite_SpaceRenderExtensionParams"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiosuite-spacerenderextensionparams
fileName: capi-ohaudiosuite-oh-audiosuite-spacerenderextensionparams
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:42"
---
# OH_AudioSuite_SpaceRenderExtensionParams

```
struct OH_AudioSuite_SpaceRenderExtensionParams {...} OH_AudioSuite_SpaceRenderExtensionParams
```

#### Overview

Defines the configuration parameters of the spatial rendering effect node in extension mode.

**Since**: 23

**Related module**: [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite)

**Header file**: [native_audio_suite_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float extRadius | Extension radius, which indicates the spatial diffusion range of the sound source. A larger value indicates a wider spatial diffusion range. The value range is [1.0, 5.0], in meters (m). |
| int32_t extAngle | Extension angle, which indicates the diffusion angle range of the sound source on the horizontal plane. A larger value indicates a wider diffusion angle. The value range is (0, 360), in degrees (°). |
