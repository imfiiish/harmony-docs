---
title: "HMS_NativeBridge_AddrInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-addrinfo
fileName: capi-nativebridge-hms-nativebridge-addrinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Wear Engine Kit（穿戴服务） > C API > 结构体"
updated: "2026-11-30 07:26:13"
---
# HMS_NativeBridge_AddrInfo

```
typedef struct {...} HMS_NativeBridge_AddrInfo
```

#### 概述

应用的地址信息结构体。

**起始版本：** 26.0.1

**相关模块：** [NativeBridge](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativebridge)

**所在头文件：** [wear_engine_slim.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-wear-engine-slim-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t sucCallback | 成功回调函数地址。 **起始版本：** 26.0.1 |
| uint32_t failCallback | 失败回调函数地址。 **起始版本：** 26.0.1 |
| uint32_t context | 应用上下文地址。 **起始版本：** 26.0.1 |
| uint32_t node | 本地节点地址。 **起始版本：** 26.0.1 |
