---
title: "AVSession_PlaybackPosition"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession-avsession-playbackposition
fileName: capi-ohavsession-avsession-playbackposition
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVSession Kit（音视频播控服务） > C API > 结构体"
updated: "2026-11-30 07:15:48"
---
# AVSession_PlaybackPosition

```
typedef struct AVSession_PlaybackPosition {...} AVSession_PlaybackPosition
```

#### 概述

媒体播放位置的相关属性。

**起始版本：** 13

**相关模块：** [OHAVSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession)

**所在头文件：** [native_avplaybackstate.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avplaybackstate-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int64_t elapsedTime | 已用时间，单位为毫秒（ms）。 |
| int64_t updateTime | 更新时间，单位为毫秒（ms）。 |
