---
title: "OH_AudioStreamInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo
fileName: capi-ohaudio-oh-audiostreaminfo
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:37"
---
# OH_AudioStreamInfo

```
typedef struct OH_AudioStreamInfo {...} OH_AudioStreamInfo
```

#### Overview

Describes the audio stream information struct, which is used to describe the basic audio format.

**Since**: 19

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**Header file**: [native_audiostream_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t samplingRate | Sampling rate, in Hz. |
| [OH_AudioChannelLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout) channelLayout | Audio channel layout. |
| [OH_AudioStream_EncodingType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_encodingtype) encodingType | Encoding type. |
| [OH_AudioStream_SampleFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_sampleformat) sampleFormat | Sampling format. |
