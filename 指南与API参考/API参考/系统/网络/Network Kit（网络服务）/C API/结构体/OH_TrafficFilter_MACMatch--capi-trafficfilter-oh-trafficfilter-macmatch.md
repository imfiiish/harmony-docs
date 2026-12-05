---
title: "OH_TrafficFilter_MACMatch"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-macmatch
fileName: capi-trafficfilter-oh-trafficfilter-macmatch
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_MACMatch

```
typedef struct OH_TrafficFilter_MACMatch {...} OH_TrafficFilter_MACMatch
```

#### 概述

MAC地址匹配条件。

**起始版本：** 26.0.1

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool enable | 是否启用MAC地址匹配，true表示启用MAC地址匹配，false表示不启用MAC地址匹配。 |
| bool invert | 是否反转匹配结果。true表示反转匹配结果，false表示不反转匹配结果。 |
| char srcMac[OH_TRAFFICFILTER_MAC_ADDRSTRLEN] | 源MAC地址（XX:XX:XX:XX:XX:XX格式）。 |
