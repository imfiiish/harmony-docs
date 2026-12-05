---
title: "Rcp_QuicIpAddress"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_ipaddress
fileName: _rcp___quic_ipaddress
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_QuicIpAddress

#### 概述

用于存储IP地址的数据结构。

**起始版本：** 26.0.0

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp_quic.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_quic_h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char [ip](#ip) [[RCP_QUIC_IP_MAX_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_quic_ip_max_len)] | 用于存储IP地址。长度不超过40字节。 |

#### 结构体成员变量说明

#### ip

```
char Rcp_QuicIpAddress::ip[RCP_QUIC_IP_MAX_LEN]
```

**描述**

用于存储IP地址。长度不超过40字节。
