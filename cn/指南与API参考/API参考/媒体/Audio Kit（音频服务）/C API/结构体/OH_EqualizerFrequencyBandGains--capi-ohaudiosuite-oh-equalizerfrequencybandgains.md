---
title: "OH_EqualizerFrequencyBandGains"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite-oh-equalizerfrequencybandgains
fileName: capi-ohaudiosuite-oh-equalizerfrequencybandgains
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:21"
---
# OH_EqualizerFrequencyBandGains

```
typedef struct OH_EqualizerFrequencyBandGains {...} OH_EqualizerFrequencyBandGains
```

#### 概述

定义音频编创均衡器效果节点配置参数。

**起始版本：** 22

**相关模块：** [OHAudioSuite](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite)

**所在头文件：** [native_audio_suite_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t gains[EQUALIZER_BAND_NUM] | 均衡器频带增益配置。数组长度EQUALIZER_BAND_NUM为10，增益输入范围为[-10, 10]，单位为dB（分贝）。 频带：31Hz、62Hz、125Hz、250Hz、500Hz、1kHz、2kHz、4kHz、8kHz、16kHz。 **起始版本：** 22 |
