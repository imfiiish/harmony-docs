---
title: "ArkUI_ImmersiveMaterial*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle
fileName: capi-arkui-nativemodule-arkui-immersivematerialhandle
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_ImmersiveMaterial*

```
typedef struct ArkUI_ImmersiveMaterial* ArkUI_ImmersiveMaterialHandle
```

#### 概述

定义指向沉浸式材质对象的指针，沉浸式材质用于实现沉浸式视觉效果对象。

可以通过[OH_ArkUI_NativeModule_ImmersiveMaterial_Create](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_immersivematerial_create)创建沉浸式材质对象，创建后必须在使用完毕时调用[OH_ArkUI_NativeModule_ImmersiveMaterial_Destroy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_immersivematerial_destroy)销毁沉浸式材质对象以释放资源，避免内存泄漏。

**起始版本：** 26.0.0

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [native_material.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-material-h)
