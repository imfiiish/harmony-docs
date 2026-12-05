---
title: "DrmSubsample"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-multimedia-drm-drmsubsample
fileName: capi-multimedia-drm-drmsubsample
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVCodec Kit（音视频编解码服务） > C API > 结构体"
updated: "2026-11-30 07:16:13"
---
# DrmSubsample

```
typedef struct DrmSubsample {...} DrmSubsample
```

#### 概述

Subsample结构类型定义。

**起始版本：** 12

**相关模块：** [Multimedia_Drm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-multimedia-drm)

**所在头文件：** [native_cencinfo.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-cencinfo-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t clearHeaderLen | 头部清流数据的长度。 |
| uint32_t payLoadLen | 加密数据的长度。 |
