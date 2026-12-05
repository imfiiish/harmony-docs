---
title: "ArkUI_SnapshotOptions"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-snapshotoptions
fileName: capi-arkui-nativemodule-arkui-snapshotoptions
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_SnapshotOptions

```
typedef struct ArkUI_SnapshotOptions ArkUI_SnapshotOptions
```

#### 概述

定义截图的可选项，用于在执行组件截图时配置截图行为，适用于需要按业务需求控制截图输出效果的场景。

使用本结构体时，应先调用[OH_ArkUI_CreateSnapshotOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_createsnapshotoptions)创建截图选项对象，并通过相关配置接口设置截图参数；再将该对象作为snapshotOptions参数传入[OH_ArkUI_GetNodeSnapshot](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-node-h#oh_arkui_getnodesnapshot)；不再使用时，必须调用[OH_ArkUI_DestroySnapshotOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_destroysnapshotoptions)释放资源。

**起始版本：** 15

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [common_attributes.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-attributes-h)
