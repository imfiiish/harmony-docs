---
title: "OH_MIDICallbacks"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohmidi-oh-midicallbacks
fileName: capi-ohmidi-oh-midicallbacks
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:27"
---
# OH_MIDICallbacks

```
typedef struct {...} OH_MIDICallbacks
```

#### 概述

客户端回调结构体，用于监听MIDI设备的热插拔事件和关键服务错误，包含设备热插拔和错误处理的回调函数指针，适用于需要在应用中实时感知MIDI设备状态变化并处理异常的场景。

**起始版本：** 24

**相关模块：** [OHMIDI](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohmidi)

**所在头文件：** [native_midi_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-midi-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_MIDICallback_OnDeviceChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-midi-base-h#oh_midicallback_ondevicechange) onDeviceChange | 处理设备热插拔事件的回调函数指针。 **起始版本：** 24 |
| [OH_MIDICallback_OnError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-midi-base-h#oh_midicallback_onerror) onError | 处理服务运行过程中发生的关键错误的回调函数指针。 **起始版本：** 24 |
