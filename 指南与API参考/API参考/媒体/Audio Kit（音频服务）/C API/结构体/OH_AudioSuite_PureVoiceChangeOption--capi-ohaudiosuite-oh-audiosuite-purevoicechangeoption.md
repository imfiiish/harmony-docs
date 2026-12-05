---
title: "OH_AudioSuite_PureVoiceChangeOption"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiosuite-purevoicechangeoption
fileName: capi-ohaudiosuite-oh-audiosuite-purevoicechangeoption
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:25"
---
# OH_AudioSuite_PureVoiceChangeOption

```
typedef struct OH_AudioSuite_PureVoiceChangeOption {...} OH_AudioSuite_PureVoiceChangeOption
```

#### 概述

定义音频编创传统变声选项。

**起始版本：** 23

**相关模块：** [OHAudioSuite](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite)

**所在头文件：** [native_audio_suite_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_AudioSuite_PureVoiceChangeGenderOption](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audiosuite_purevoicechangegenderoption) optionGender | 指定传统变声性别。 |
| [OH_AudioSuite_PureVoiceChangeType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audiosuite_purevoicechangetype) optionType | 指定传统变声类型。 |
| float pitch | 指定传统变声音调。如果使用系统中的默认音调以获得最佳效果，设置为[宏定义](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h#宏定义)中的OH_PURE_VOICE_DEFAULT_PITCH。 设置自定义音调的取值范围为[0.3f, 3.0f]。 |
