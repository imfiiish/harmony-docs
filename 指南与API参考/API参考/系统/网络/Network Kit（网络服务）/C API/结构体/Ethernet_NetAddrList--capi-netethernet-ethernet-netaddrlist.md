---
title: "Ethernet_NetAddrList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrlist
fileName: capi-netethernet-ethernet-netaddrlist
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Ethernet_NetAddrList

```
typedef struct Ethernet_NetAddrList {...} Ethernet_NetAddrList
```

#### 概述

以太网网卡网络地址列表。

**起始版本：** 26.0.0

**相关模块：** [NetEthernet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet)

**所在头文件：** [net_ethernet_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Ethernet_NetAddrInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrinfo) netAddrList[ETHERNET_MAX_NET_SIZE] | 以太网网络地址列表。 |
| int32_t netAddrListSize | netAddrList的实际大小。 |
