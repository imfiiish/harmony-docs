---
title: "OH_AudioConverter_Format"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-audioconverter-oh-audioconverter-format
fileName: capi-audioconverter-oh-audioconverter-format
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# OH_AudioConverter_Format

```
typedef struct OH_AudioConverter_Format {...} OH_AudioConverter_Format
```

#### 概述

定义音频转换器格式数据结构，用于描述基本音频格式。

**起始版本：** 26.0.0

**相关模块：** [OHAudioSuite](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite)

**所在头文件：** [native_audio_converter.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-converter-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_Audio_EncodingType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_encodingtype) encodingType | 音频编码格式类型。 **起始版本：** 26.0.0 |
| [OH_Audio_SampleRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate) samplingRate | 音频采样率。 **起始版本：** 26.0.0 |
| [OH_AudioChannelLayout](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout) channelLayout | 音频声道布局。 **起始版本：** 26.0.0 |
| [OH_Audio_SampleFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_sampleformat) sampleFormat | 音频采样格式。 **起始版本：** 26.0.0 |
