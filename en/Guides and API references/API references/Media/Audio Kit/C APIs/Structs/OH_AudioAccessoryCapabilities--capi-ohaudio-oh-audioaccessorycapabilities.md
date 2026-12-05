---
title: "OH_AudioAccessoryCapabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessorycapabilities
fileName: capi-ohaudio-oh-audioaccessorycapabilities
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:35"
---
# OH_AudioAccessoryCapabilities

```
typedef struct {...} OH_AudioAccessoryCapabilities
```

#### Overview

Defines the capabilities of an audio accessory.

The caller must set **structSize** to sizeof(OH_AudioAccessoryCapabilities).

**Since:** 26.0.0

**Related module:** [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**File to include:** [native_audio_accessory_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-accessory-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t structSize | Size of the struct, in bytes. The caller must initialize this field. |
| const [OH_AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamProperties | Array of supported audio stream configurations. Each entry represents a valid combination of sampling rate, sampling format, and channel count. The system performs a deep copy of this array. |
| uint32_t streamPropertyCount | Number of supported audio stream configurations. |
