---
title: "MediaKeySession"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm-mediakeysession
fileName: capi-drm-mediakeysession
lang: cn
section: "指南与API参考 > API参考 > 媒体 > DRM Kit（数字版权保护服务） > C API > 结构体"
updated: "2026-11-30 07:16:08"
---
# MediaKeySession

```
typedef struct MediaKeySession MediaKeySession
```

#### 概述

MediaKeySession结构，用于表示一个媒体密钥会话实例。MediaKeySession是DRM解密流程的核心组件，负责生成许可证请求、处理许可证响应、管理密钥状态等功能。每个MediaKeySession实例对应一个播放会话的密钥解密过程。

通过OH_MediaKeySystem_CreateMediaKeySession接口创建实例，通过OH_MediaKeySession_Destroy接口销毁实例。每个MediaKeySystem可创建多个MediaKeySession实例，用于处理不同的播放会话。

**起始版本：** 11

**相关模块：** [Drm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm)

**所在头文件：** [native_drm_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-drm-common-h)
