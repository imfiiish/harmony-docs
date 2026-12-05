---
title: "ArkUI_XComponentSurfaceConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig
fileName: capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_XComponentSurfaceConfig

```
typedef struct ArkUI_XComponentSurfaceConfig ArkUI_XComponentSurfaceConfig
```

#### 概述

定义该Surface配置，用于设置XComponent组件持有的Surface在渲染时是否被视为不透明。适用于对XComponent渲染性能有要求的场景，将Surface设置为不透明可以减少渲染合成开销，提升渲染性能。需要注意的是，仅当Surface实际渲染的内容全部为不透明时才应设置为不透明，否则可能导致渲染异常。

**起始版本：** 22

**相关模块：** [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**所在头文件：** [native_interface_xcomponent.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-interface-xcomponent-h)
