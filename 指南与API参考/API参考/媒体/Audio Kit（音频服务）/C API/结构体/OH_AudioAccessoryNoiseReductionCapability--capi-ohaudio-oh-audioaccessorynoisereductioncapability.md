---
title: "OH_AudioAccessoryNoiseReductionCapability"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessorynoisereductioncapability
fileName: capi-ohaudio-oh-audioaccessorynoisereductioncapability
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:16"
---
# OH_AudioAccessoryNoiseReductionCapability

```
typedef struct {...} OH_AudioAccessoryNoiseReductionCapability
```

#### 概述

定义音频配件的降噪能力。

**起始版本：** 26.0.0

**相关模块：** [OHAudio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio)

**所在头文件：** [native_audio_accessory_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-accessory-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t structSize | 结构体大小，单位为字节（Byte）。 调用方需初始化此字段。 系统通过此字段校验结构体大小。 |
| const [OH_AudioNoiseReductionMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-common-h#oh_audionoisereductionmode) *supportedModes | 支持的降噪模式数组。 |
| uint32_t supportedModeCount | 支持的降噪模式数量。 |
| [OH_AudioNoiseReductionMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-common-h#oh_audionoisereductionmode) currentMode | 设备当前降噪模式。 表示注册能力时的初始状态。 |
