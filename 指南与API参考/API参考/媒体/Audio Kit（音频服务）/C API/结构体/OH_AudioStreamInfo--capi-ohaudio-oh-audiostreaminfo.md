---
title: "OH_AudioStreamInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo
fileName: capi-ohaudio-oh-audiostreaminfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:16"
---
# OH_AudioStreamInfo

```
typedef struct OH_AudioStreamInfo {...} OH_AudioStreamInfo
```

#### 概述

定义音频流信息结构体，用于描述基本音频格式。

**起始版本：** 19

**相关模块：** [OHAudio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio)

**所在头文件：** [native_audiostream_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audiostream-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t samplingRate | 音频流采样率。单位为赫兹（Hz）。 |
| [OH_AudioChannelLayout](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout) channelLayout | 音频流声道布局。 |
| [OH_AudioStream_EncodingType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_encodingtype) encodingType | 音频流编码类型。 |
| [OH_AudioStream_SampleFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_sampleformat) sampleFormat | 音频流采样格式。 |
