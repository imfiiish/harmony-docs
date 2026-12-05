---
title: "ArkUI_LightEffectOptions*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptionshandle
fileName: capi-arkui-nativemodule-arkui-lighteffectoptionshandle
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_LightEffectOptions*

```
typedef ArkUI_LightEffectOptions* ArkUI_LightEffectOptionsHandle
```

#### 概述

定义指向光感交互效果配置对象的指针，开发者通过该指针可配置和管理沉浸式材质的光感交互效果参数。

必须通过[OH_ArkUI_NativeModule_LightEffectOptions_Create](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_lighteffectoptions_create)创建光感交互效果配置对象，使用完毕后必须调用[OH_ArkUI_NativeModule_LightEffectOptions_Destroy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_lighteffectoptions_destroy)接口销毁配置对象以释放资源，销毁后继续使用该指针会导致未定义行为。两者必须配对使用。未调用Destroy销毁对象会导致资源泄漏。

**起始版本：** 26.0.0

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [native_material.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-material-h)
