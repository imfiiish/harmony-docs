---
title: "OH_AudioSession_StateChangedEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio-oh-audiosession-statechangedevent
fileName: capi-ohaudio-oh-audiosession-statechangedevent
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:15:52"
---
# OH_AudioSession_StateChangedEvent

```
typedef struct OH_AudioSession_StateChangedEvent {...} OH_AudioSession_StateChangedEvent
```

#### 概述

音频会话状态变更事件。

**起始版本：** 20

**相关模块：** [OHAudio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio)

**所在头文件：** [native_audio_session_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-session-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_AudioSession_StateChangeHint](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-session-manager-h#oh_audiosession_statechangehint) stateChangeHint | 音频会话状态变更提示，用于表示状态变化的类型，如静音、取消静音、暂停、恢复等。 |
