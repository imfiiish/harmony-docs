---
title: "Rcp_Timeout"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___timeout
fileName: _rcp___timeout
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_Timeout

#### 概述

请求的超时配置。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t [connectMs](#connectms) | 连接超时时间。默认值为60000毫秒。 |
| uint32_t [transferMs](#transferms) | 传输超时时间。默认值为60000毫秒。 |

#### 结构体成员变量说明

#### connectMs

```
uint32_t Rcp_Timeout::connectMs
```

**描述**

连接超时时间。默认值为60000毫秒。

#### transferMs

```
uint32_t Rcp_Timeout::transferMs
```

**描述**

传输超时时间。默认值为60000毫秒。
