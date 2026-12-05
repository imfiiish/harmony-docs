---
title: "ArkUI_Context"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-context
fileName: capi-arkui-nativemodule-arkui-context
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:19:08"
---
# ArkUI_Context

```
typedef struct ArkUI_Context ArkUI_Context
```

#### 概述

ArkUI native UI的上下文实例对象，用于表示组件所在页面的UIContext。其指针类型为[ArkUI_ContextHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-context8h)，开发者可通过[OH_ArkUI_GetContextByNode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-node-h#oh_arkui_getcontextbynode)获取对应上下文，并将其作为拖拽操作、动画、UI任务调度等接口的上下文入参。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [common_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-type-h)
