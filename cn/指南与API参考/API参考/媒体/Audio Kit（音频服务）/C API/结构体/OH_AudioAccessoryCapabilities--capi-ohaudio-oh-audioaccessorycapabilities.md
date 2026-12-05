---
title: "OH_AudioAccessoryCapabilities"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessorycapabilities
fileName: capi-ohaudio-oh-audioaccessorycapabilities
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:16"
---
# OH_AudioAccessoryCapabilities

```
typedef struct {...} OH_AudioAccessoryCapabilities
```

#### 概述

定义音频配件的能力。

调用方需将structSize设置为sizeof(OH_AudioAccessoryCapabilities)。

**起始版本：** 26.0.0

**相关模块：** [OHAudio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio)

**所在头文件：** [native_audio_accessory_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-accessory-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t structSize | 结构体大小，单位为字节（Byte）。 调用方需初始化此字段。 |
| const [OH_AudioStreamInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamProperties | 支持的音频流配置数组。 每个条目表示采样率、采样格式和声道数的有效组合。 系统会对此数组进行深拷贝。 |
| uint32_t streamPropertyCount | 支持的音频流配置数量。 |
