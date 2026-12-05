---
title: "DRM_MediaKeySystemInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm-drm-mediakeysysteminfo
fileName: capi-drm-drm-mediakeysysteminfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > DRM Kit（数字版权保护服务） > C API > 结构体"
updated: "2026-11-30 07:16:02"
---
# DRM_MediaKeySystemInfo

```
typedef struct DRM_MediaKeySystemInfo {...} DRM_MediaKeySystemInfo
```

#### 概述

加密媒体内容的DRM信息。

**起始版本：** 11

**相关模块：** [Drm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm)

**所在头文件：** [native_drm_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-drm-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t psshCount | PSSH信息的数量，表示psshInfo数组中有效元素的个数。一个媒体文件可能包含多个DRM系统的PSSH，取值范围为[0, MAX_PSSH_INFO_COUNT]。 |
| [DRM_PsshInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm-drm-psshinfo) psshInfo[MAX_PSSH_INFO_COUNT] | PSSH信息数组，每项包含一个DRM内容保护系统专用头的信息。数组长度由MAX_PSSH_INFO_COUNT宏定义，每项包含DRM系统UUID和初始化数据。 |
