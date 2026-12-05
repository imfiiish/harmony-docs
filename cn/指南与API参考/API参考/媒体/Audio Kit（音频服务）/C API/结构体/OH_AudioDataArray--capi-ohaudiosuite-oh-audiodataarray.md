---
title: "OH_AudioDataArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiodataarray
fileName: capi-ohaudiosuite-oh-audiodataarray
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:21"
---
# OH_AudioDataArray

```
typedef struct OH_AudioDataArray {...} OH_AudioDataArray
```

#### 概述

定义多路输出渲染接口的输出数据描述。当管线中存在多输出效果节点时，通过多输出渲染接口获取处理过后的音频数据。

**起始版本：** 22

**相关模块：** [OHAudioSuite](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite)

**所在头文件：** [native_audio_suite_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| void **audioDataArray | 输出的音频数据地址。 |
| int32_t arraySize | 音频数据audioDataArray数组的元素个数。 |
| int32_t requestFrameSize | audioDataArray数组中每个地址指向的内存大小，单位为字节（Byte）。应确保每个地址指向的内存大小均符合requestFrameSize字段定义。 |
