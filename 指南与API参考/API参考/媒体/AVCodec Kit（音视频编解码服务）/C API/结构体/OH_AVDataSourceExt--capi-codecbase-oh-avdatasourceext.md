---
title: "OH_AVDataSourceExt"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-codecbase-oh-avdatasourceext
fileName: capi-codecbase-oh-avdatasourceext
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVCodec Kit（音视频编解码服务） > C API > 结构体"
updated: "2026-11-30 07:15:56"
---
# OH_AVDataSourceExt

```
typedef struct OH_AVDataSourceExt {...} OH_AVDataSourceExt
```

#### 概述

用户自定义数据源，回调支持通过userData传递用户自定义数据。

**起始版本：** 20

**相关模块：** [CodecBase](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-codecbase)

**所在头文件：** [native_avcodec_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int64_t size | 数据源的总大小，单位为字节。 |
| [OH_AVDataSourceReadAtExt](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avdatasourcereadatext) readAt | 数据源的数据读取回调。 |
