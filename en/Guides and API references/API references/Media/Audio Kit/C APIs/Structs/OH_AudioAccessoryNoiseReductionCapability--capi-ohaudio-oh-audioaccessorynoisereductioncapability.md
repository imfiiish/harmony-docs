---
title: "OH_AudioAccessoryNoiseReductionCapability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessorynoisereductioncapability
fileName: capi-ohaudio-oh-audioaccessorynoisereductioncapability
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:35"
---
# OH_AudioAccessoryNoiseReductionCapability

```
typedef struct {...} OH_AudioAccessoryNoiseReductionCapability
```

#### Overview

Defines the noise reduction capability of an audio accessory.

**Since:** 26.0.0

**Related module:** [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**File to include:** [native_audio_accessory_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-accessory-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t structSize | Struct size, in bytes. The caller must initialize this field. The system verifies the struct size through this field. |
| const [OH_AudioNoiseReductionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audionoisereductionmode) *supportedModes | Array of supported noise reduction modes. |
| uint32_t supportedModeCount | Number of supported noise reduction modes. |
| [OH_AudioNoiseReductionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audionoisereductionmode) currentMode | Current noise reduction mode of the device. It indicates the initial state when the capability is registered. |
