---
title: "Ethernet_MacAddrInfoList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet-ethernet-macaddrinfolist
fileName: capi-netethernet-ethernet-macaddrinfolist
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Ethernet_MacAddrInfoList

```
typedef struct Ethernet_MacAddrInfoList {...} Ethernet_MacAddrInfoList
```

#### 概述

以太网网卡MAC地址信息列表。

**起始版本：** 26.0.0

**相关模块：** [NetEthernet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet)

**所在头文件：** [net_ethernet_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Ethernet_MacAddressInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet-ethernet-macaddressinfo) macInfoList[ETHERNET_MAX_NET_SIZE] | 以太网网卡MAC地址列表。 |
| int32_t macInfoListSize | macInfoList数组的实际大小。 |
