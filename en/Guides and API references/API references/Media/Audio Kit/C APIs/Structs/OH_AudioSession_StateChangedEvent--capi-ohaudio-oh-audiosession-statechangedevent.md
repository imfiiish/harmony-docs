---
title: "OH_AudioSession_StateChangedEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiosession-statechangedevent
fileName: capi-ohaudio-oh-audiosession-statechangedevent
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:05"
---
# OH_AudioSession_StateChangedEvent

```
typedef struct OH_AudioSession_StateChangedEvent {...} OH_AudioSession_StateChangedEvent
```

#### Overview

The struct describes the event indicating that the audio session state changes.

**Since**: 20

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**Header file**: [native_audio_session_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-session-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AudioSession_StateChangeHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-session-manager-h#oh_audiosession_statechangehint) stateChangeHint | Audio session state change hint, which indicates the type of state change, such as mute, unmute, pause, and resume. |
