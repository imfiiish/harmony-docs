---
title: "OH_AVCodecCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-codecbase-oh-avcodeccallback
fileName: capi-codecbase-oh-avcodeccallback
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVCodec Kit（音视频编解码服务） > C API > 结构体"
updated: "2026-11-30 07:15:49"
---
# OH_AVCodecCallback

```
typedef struct OH_AVCodecCallback {...} OH_AVCodecCallback
```

#### 概述

OH_AVCodec中所有异步回调函数指针的集合。将该结构体的实例注册到OH_AVCodec实例中，并处理回调上报的信息，以保证OH_AVCodec的正常运行。

使用指导请参见[视频编码](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/video-encoding)中的“Surface模式步骤-4或Buffer模式步骤-3”。

**起始版本：** 11

**相关模块：** [CodecBase](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-codecbase)

**所在头文件：** [native_avcodec_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_AVCodecOnError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconerror) onError | 监控编解码器操作错误。 |
| [OH_AVCodecOnStreamChanged](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconstreamchanged) onStreamChanged | 监控编解码器流变化。 |
| [OH_AVCodecOnNeedInputBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconneedinputbuffer) onNeedInputBuffer | 监控编解码器需要输入数据。 |
| [OH_AVCodecOnNewOutputBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconnewoutputbuffer) onNewOutputBuffer | 监控编解码器已生成输出数据。 |
