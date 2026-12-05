---
title: "ArkUI_Context*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-context8h
fileName: capi-arkui-nativemodule-arkui-context8h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:19:34"
---
# ArkUI_Context*

```
typedef struct ArkUI_Context* ArkUI_ContextHandle
```

#### 概述

ArkUI在Native侧的上下文实例对象指针，用于表示组件所在页面的UIContext。开发者可通过[OH_ArkUI_GetContextByNode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-node-h#oh_arkui_getcontextbynode)或[OH_ArkUI_GetContextFromNapiValue](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-node-napi-h#oh_arkui_getcontextfromnapivalue)获取该指针，并将其作为UI任务调度、动画、焦点控制等接口的上下文入参。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [common_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-type-h)
