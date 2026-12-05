---
title: "MediaLibrary_RequestId"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid
fileName: capi-mediaassetmanager-medialibrary-requestid
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Library Kit（媒体文件管理服务） > C API > 结构体"
updated: "2026-11-30 07:15:44"
---
# MediaLibrary_RequestId

```
typedef struct MediaLibrary_RequestId {...} MediaLibrary_RequestId
```

#### 概述

定义请求ID。

当请求媒体库资源时，会返回此类型。

请求ID可用于取消对应的媒体库资源请求。

如果请求失败，值将全为零，如 "00000000-0000-0000-0000-000000000000"。

**起始版本：** 12

**相关模块：** [MediaAssetManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager)

**所在头文件：** [media_asset_base_capi.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char requestId[UUID_STR_MAX_LENGTH] | 请求ID，用于标识媒体库资源请求，可用于取消该请求。 |
