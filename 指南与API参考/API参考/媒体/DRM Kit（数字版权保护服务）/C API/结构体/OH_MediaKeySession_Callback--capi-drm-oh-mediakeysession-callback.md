---
title: "OH_MediaKeySession_Callback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm-oh-mediakeysession-callback
fileName: capi-drm-oh-mediakeysession-callback
lang: cn
section: "指南与API参考 > API参考 > 媒体 > DRM Kit（数字版权保护服务） > C API > 结构体"
updated: "2026-11-30 07:16:10"
---
# OH_MediaKeySession_Callback

```
typedef struct OH_MediaKeySession_Callback {...} OH_MediaKeySession_Callback
```

#### 概述

OH_MediaKeySession_Callback结构体，用于监听密钥过期、密钥更改等事件，返回媒体密钥会话实例，适用于多个媒体密钥会话的解密场景。

**起始版本：** 12

**相关模块：** [Drm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drm)

**所在头文件：** [native_mediakeysession.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-mediakeysession-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_MediaKeySession_EventCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-mediakeysession-h#oh_mediakeysession_eventcallback) eventCallback | 正常事件回调函数指针，用于处理密钥过期等常规事件。当MediaKeySession状态发生常规变化时，系统会调用此回调函数通知应用。 |
| [OH_MediaKeySession_KeyChangeCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-mediakeysession-h#oh_mediakeysession_keychangecallback) keyChangeCallback | 密钥更改事件回调函数指针，用于处理密钥状态变化事件。当密钥状态发生变化（如密钥可用、密钥过期等）时，系统会调用此回调函数通知应用，回调参数中包含变化的密钥信息。 |
