---
title: "MediaKeySystem"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm-mediakeysystem
fileName: capi-drm-mediakeysystem
lang: cn
section: "指南与API参考 > API参考 > 媒体 > DRM Kit（数字版权保护服务） > C API > 结构体"
updated: "2026-11-30 07:16:07"
---
# MediaKeySystem

```
typedef struct MediaKeySystem MediaKeySystem
```

#### 概述

MediaKeySystem结构，用于表示一个媒体密钥系统实例。MediaKeySystem提供数字版权保护能力，负责DRM插件配置管理、设备证书管理、统计信息获取、内容保护级别查询以及创建MediaKeySession等功能。通过OH_MediaKeySystem_Create接口创建实例，通过OH_MediaKeySystem_Destroy接口销毁实例。

**起始版本：** 11

**相关模块：** [Drm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm)

**所在头文件：** [native_drm_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-drm-common-h)
