---
title: "OH_AudioDeviceDescriptorArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio-oh-audiodevicedescriptorarray
fileName: capi-ohaudio-oh-audiodevicedescriptorarray
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:05"
---
# OH_AudioDeviceDescriptorArray

```
typedef struct OH_AudioDeviceDescriptorArray {...} OH_AudioDeviceDescriptorArray
```

#### 概述

声明音频设备描述符数组的结构体。

**起始版本：** 12

**相关模块：** [OHAudio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio)

**所在头文件：** [native_audio_device_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-device-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t size | 音频设备描述符数组元素个数。 |
| [OH_AudioDeviceDescriptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudio-oh-audiodevicedescriptor)** descriptors | 音频设备描述符数组。 |
