---
title: "ArkUI_CustomDialogOptions"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions
fileName: capi-arkui-nativemodule-arkui-customdialogoptions
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:30"
---
# ArkUI_CustomDialogOptions

```
typedef struct ArkUI_CustomDialogOptions ArkUI_CustomDialogOptions
```

#### 概述

定义自定义弹窗的选项对象。该对象不暴露任何成员字段，开发者通过 [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule) 中以 OH_ArkUI_CustomDialog_Set 为前缀的接口（如设置背景、圆角、阴影、模糊、位置、模态等）配置弹窗属性，再调用 OH_ArkUI_CustomDialog_OpenDialog 打开弹窗。

**起始版本：** 19

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [native_dialog.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-dialog-h)
