---
title: "OH_MIDIPortInformation"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohmidi-oh-midiportinformation
fileName: capi-ohmidi-oh-midiportinformation
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:27"
---
# OH_MIDIPortInformation

```
typedef struct {...} OH_MIDIPortInformation
```

#### 概述

端口信息结构体。用于枚举和标识MIDI设备端口，包含可显示的端口名称、端口索引、所属设备ID及端口方向（输入或输出）等关键信息，便于开发者在MIDI应用中管理和操作各端口。

**起始版本：** 24

**相关模块：** [OHMIDI](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohmidi)

**所在头文件：** [native_midi_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-midi-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t portIndex | 端口在设备中的索引号。 **起始版本：** 24 |
| int64_t deviceId | 端口所属的MIDI设备ID。 **起始版本：** 24 |
| [OH_MIDIPortDirection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-midi-base-h#oh_midiportdirection) direction | 端口方向（输入或输出）。 **起始版本：** 24 |
| char name[64] | 端口名称。 **起始版本：** 24 |
