---
title: "OH_AudioSession_Strategy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiosession-strategy
fileName: capi-ohaudio-oh-audiosession-strategy
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:02"
---
# OH_AudioSession_Strategy

```
typedef struct OH_AudioSession_Strategy {...} OH_AudioSession_Strategy;
```

#### Overview

The struct describes an audio session strategy.

Since API version 24, this struct has been moved from **native_audio_session_manager.h** to **native_audio_session_base.h**.

Before API version 24, use this struct only when **native_audio_session_manager.h** is referenced. Since API version 24, this struct can be used as long as **native_audio_session_manager.h** or **native_audio_session_base.h** is referenced.

**Since**: 12

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**Header file:** [native_audio_session_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-session-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AudioSession_ConcurrencyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-session-base-h#oh_audiosession_concurrencymode) concurrencyMode | Audio concurrency mode. |
