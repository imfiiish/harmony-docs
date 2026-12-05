---
title: "OH_AudioSuite_PureVoiceChangeOption"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiosuite-purevoicechangeoption
fileName: capi-ohaudiosuite-oh-audiosuite-purevoicechangeoption
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:42"
---
# OH_AudioSuite_PureVoiceChangeOption

```
typedef struct OH_AudioSuite_PureVoiceChangeOption {...} OH_AudioSuite_PureVoiceChangeOption
```

#### Overview

Defines pure voice change options for audio creation.

**Since**: 23

**Related module**: [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite)

**Header file**: [native_audio_suite_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AudioSuite_PureVoiceChangeGenderOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audiosuite_purevoicechangegenderoption) optionGender | Specifies the gender for the traditional voice change. |
| [OH_AudioSuite_PureVoiceChangeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audiosuite_purevoicechangetype) optionType | Specifies the type of the traditional voice change. |
| float pitch | Specifies the pitch of the traditional voice change. Set it to OH_PURE_VOICE_DEFAULT_PITCH in [Macros](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#macros) to use the default pitch for the best effect. The value range for a custom pitch is [0.3f, 3.0f]. |
