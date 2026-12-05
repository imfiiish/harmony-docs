---
title: "OH_TrafficFilter_IPMulti"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmulti
fileName: capi-trafficfilter-oh-trafficfilter-ipmulti
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_IPMulti

```
typedef struct OH_TrafficFilter_IPMulti {...} OH_TrafficFilter_IPMulti
```

#### 概述

多IP匹配的IP匹配值。

**起始版本：** 26.0.0

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t ipCount | 数组中的IP地址数量。 |
| [OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) ips[OH_TRAFFICFILTER_MAX_MULTI_IP_COUNT] | IP地址数组。 |
