---
title: "OH_AVCodecBufferAttr"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-core-oh-avcodecbufferattr
fileName: capi-core-oh-avcodecbufferattr
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVCodec Kit（音视频编解码服务） > C API > 结构体"
updated: "2026-11-30 07:16:07"
---
# OH_AVCodecBufferAttr

```
typedef struct OH_AVCodecBufferAttr {...} OH_AVCodecBufferAttr
```

#### 概述

定义OH_AVCodec的缓冲区描述信息。

**起始版本：** 9

**相关模块：** [Core](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-core)

**所在头文件：** [native_avbuffer_info.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avbuffer-info-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int64_t pts | 此缓冲区的显示时间戳（以微秒为单位）。 |
| int32_t size | 缓冲区中包含的数据的大小（以字节为单位）。 |
| int32_t offset | 此缓冲区中有效数据的起始偏移量（以字节为单位）。 |
| uint32_t flags | 此缓冲区具有的标志，请参阅[OH_AVCodecBufferFlags](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avbuffer-info-h#oh_avcodecbufferflags)。 |
