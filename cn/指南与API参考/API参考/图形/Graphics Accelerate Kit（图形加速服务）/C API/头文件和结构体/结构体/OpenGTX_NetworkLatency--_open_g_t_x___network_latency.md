---
title: "OpenGTX_NetworkLatency"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_open_g_t_x___network_latency
fileName: _open_g_t_x___network_latency
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# OpenGTX_NetworkLatency

#### 概述

此结构体描述当前设备网络延迟信息，游戏应用获取到网络延迟后传递此参数。该参数通常用于针对性优化网络延迟。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [opengtx_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/opengtx__base_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t [total](#total) | 游戏的总时延，单位：ms，取值范围：[0,200]。 |
| int32_t [up](#up) | 游戏上行时延，单位：ms，取值范围：[0,200]。 |
| int32_t [down](#down) | 游戏下行时延，单位：ms，取值范围：[0,200]。 |

#### 结构体成员变量说明

#### down

```
int32_t OpenGTX_NetworkLatency::down
```

**描述**

游戏下行时延，单位：ms，取值范围：[0,200]。

#### total

```
int32_t OpenGTX_NetworkLatency::total
```

**描述**

游戏的总时延，单位：ms，取值范围：[0,200]。

#### up

```
int32_t OpenGTX_NetworkLatency::up
```

**描述**

游戏上行时延，单位：ms，取值范围：[0,200]。
