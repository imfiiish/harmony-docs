---
title: "wear_engine_slim.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-wear-engine-slim-h
fileName: capi-wear-engine-slim-h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Wear Engine Kit（穿戴服务） > C API > 头文件"
updated: "2026-11-30 07:26:09"
---
# wear_engine_slim.h

#### 概述

为动态库和应用间提供数据交互能力。

**引用文件：** <wear_engine_slim.h>

**库：** libwear_engine_slim_ndk.so

**系统能力：** SystemCapability.Health.WearEngine.Slim

**起始版本：** 26.0.1

**相关模块：** [NativeBridge](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativebridge)

#### 汇总

#### 结构体

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [HMS_NativeBridge_OnGoingInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-ongoinginfo) | HMS_NativeBridge_OnGoingInfo | 控制小图标显示状态的信息结构体。 |
| [HMS_NativeBridge_AddrInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-addrinfo) | HMS_NativeBridge_AddrInfo | 应用的地址信息结构体。 |

#### 函数

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [typedef void (*HMS_NativeBridge_InstallerCallback)(const uint8_t resultCode, const void *resultMessage)](#hms_nativebridge_installercallback) | HMS_NativeBridge_InstallerCallback | 当应用小图标显示时长到期后，设备将回调通知应用。 |
| [void HMS_NativeBridge_CallbackJs(const char* params, uint32_t useCallback, uint32_t context)](#hms_nativebridge_callbackjs) | - | 动态库回调至应用的函数。 |
| [void HMS_NativeBridge_MemoryFree(const void *addrInfo)](#hms_nativebridge_memoryfree) | - | 释放内存地址，同一地址不可重复释放。 |
| [void HMS_NativeBridge_SetOngoingDisplay(HMS_NativeBridge_OnGoingInfo info)](#hms_nativebridge_setongoingdisplay) | - | 将后台运行的应用以小图标形式显示在前台，点击小图标后可拉起或进入应用。 |

#### 函数说明

#### HMS_NativeBridge_InstallerCallback()

```
typedef void (*HMS_NativeBridge_InstallerCallback)(const uint8_t resultCode, const void *resultMessage)
```

**描述**

当应用小图标显示时长到期后，设备将回调通知应用。

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| const uint8_t resultCode | 错误码。 |
| const void *resultMessage | 错误描述。 |

#### HMS_NativeBridge_CallbackJs()

```
void HMS_NativeBridge_CallbackJs(const char* params, uint32_t useCallback, uint32_t context)
```

**描述**

动态库回调至应用的函数。

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| const char* params | 动态库传递给应用的数据。 |
| uint32_t useCallback | 动态库回调至应用的回调函数地址。 |
| uint32_t context | 动态库回调至应用的上下文地址。 |

#### HMS_NativeBridge_MemoryFree()

```
void HMS_NativeBridge_MemoryFree(const void *addrInfo)
```

**描述**

释放内存地址，同一地址不可重复释放。

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| const void *addrInfo | HMS_Native_AddrInfo结构体指针，不可为空。 |

#### HMS_NativeBridge_SetOngoingDisplay()

```
void HMS_NativeBridge_SetOngoingDisplay(HMS_NativeBridge_OnGoingInfo info)
```

**描述**

将后台运行的应用以小图标形式显示在前台，点击小图标后可拉起或进入应用。

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [HMS_NativeBridge_OnGoingInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-ongoinginfo) info | 用于控制小图标显示与否的结构体信息，由调用该函数的应用传入。 |
