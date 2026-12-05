---
title: "Ethernet_MacAddressInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet-ethernet-macaddressinfo
fileName: capi-netethernet-ethernet-macaddressinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Ethernet_MacAddressInfo

```
typedef struct Ethernet_MacAddressInfo {...} Ethernet_MacAddressInfo
```

#### 概述

以太网网卡MAC地址信息。

**起始版本：** 26.0.0

**相关模块：** [NetEthernet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netethernet)

**所在头文件：** [net_ethernet_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char ifaceName[ETHERNET_MAX_STR_LEN] | 以太网网卡名称。 |
| char macAddr[ETHERNET_MAX_STR_LEN] | 以太网网卡MAC地址。 |
