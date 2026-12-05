---
title: "ArkUI_StringAsyncEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-stringasyncevent
fileName: capi-arkui-nativemodule-arkui-stringasyncevent
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_StringAsyncEvent

```
typedef struct {...} ArkUI_StringAsyncEvent
```

#### 概述

定义组件回调事件使用字符串参数的类型，用于在组件异步事件回调中传递字符串数据，适用于组件回调事件需要携带文本信息的场景。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [native_node.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-node-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char* pStr | 组件回调事件中传递的字符串数据。 |
