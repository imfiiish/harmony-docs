---
title: "ArkUI_DialogDismissEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-dialogdismissevent
fileName: capi-arkui-nativemodule-arkui-dialogdismissevent
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:30"
---
# ArkUI_DialogDismissEvent

```
typedef struct ArkUI_DialogDismissEvent ArkUI_DialogDismissEvent
```

#### 概述

定义弹窗关闭事件对象，用于在弹窗被关闭时通知开发者，适用于需要监听弹窗关闭事件的场景。该事件对象采用回调机制，当弹窗触发关闭操作时，系统会创建并传递此事件对象到开发者注册的回调函数中，开发者可通过该对象获取关闭原因、设置是否拦截关闭或传递自定义数据。该事件对象不暴露内部成员，需通过对应的接口（如 [OH_ArkUI_DialogDismissEvent_SetShouldBlockDismiss](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_dialogdismissevent_setshouldblockdismiss)、[OH_ArkUI_DialogDismissEvent_GetUserData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_dialogdismissevent_getuserdata)、[OH_ArkUI_DialogDismissEvent_GetDismissReason](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_dialogdismissevent_getdismissreason)）获取或设置相关信息。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [native_dialog.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-dialog-h)
