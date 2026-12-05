---
title: "OH_AVDataSource"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-codecbase-oh-avdatasource
fileName: capi-codecbase-oh-avdatasource
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVCodec Kit（音视频编解码服务） > C API > 结构体"
updated: "2026-11-30 07:15:52"
---
# OH_AVDataSource

```
typedef struct OH_AVDataSource {...} OH_AVDataSource
```

#### 概述

用户自定义数据源。

**起始版本：** 12

**相关模块：** [CodecBase](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-codecbase)

**所在头文件：** [native_avcodec_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int64_t size | 数据源的总大小，单位为字节。 |
| [OH_AVDataSourceReadAt](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avdatasourcereadat) readAt | 数据源的数据读取回调。 |
