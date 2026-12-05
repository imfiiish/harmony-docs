---
title: "ArkUI_ContextCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-contextcallback
fileName: capi-arkui-nativemodule-arkui-contextcallback
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_ContextCallback

```
typedef struct {...} ArkUI_ContextCallback
```

#### 概述

事件回调类型，用于定义回调函数及其用户自定义数据。使用该类型的接口触发回调时，会调用callback，并将userData作为参数传入。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [common_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| void* userData | 用户自定义数据，在回调时作为参数传入。 |

#### 成员函数

| 名称 | 描述 |
| --- | --- |
| [void (*callback)(void* userData)](#callback) | 事件触发时执行的回调函数，调用时会传入userData指向的用户自定义数据。 |

#### 成员函数说明

#### callback()

```
void (*callback)(void* userData)
```

**描述：**

事件触发时执行的回调函数，无返回值。触发该回调时，会将userData指向的用户自定义数据作为参数传入，用于执行自定义处理逻辑。具体触发时机由使用该类型的接口定义。
