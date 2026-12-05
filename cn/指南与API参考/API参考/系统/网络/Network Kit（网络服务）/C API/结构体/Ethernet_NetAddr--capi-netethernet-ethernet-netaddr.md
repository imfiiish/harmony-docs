---
title: "Ethernet_NetAddr"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet-ethernet-netaddr
fileName: capi-netethernet-ethernet-netaddr
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Ethernet_NetAddr

```
typedef struct Ethernet_NetAddr {...} Ethernet_NetAddr
```

#### 概述

网络地址。

**起始版本：** 26.0.0

**相关模块：** [NetEthernet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet)

**所在头文件：** [net_ethernet_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t family | 网络地址族。IPv4 = 1，IPv6 = 2。 |
| uint8_t prefixlen | 前缀长度。 |
| uint16_t port | 端口号。 |
| char address[ETHERNET_MAX_STR_LEN] | IP地址。 |
