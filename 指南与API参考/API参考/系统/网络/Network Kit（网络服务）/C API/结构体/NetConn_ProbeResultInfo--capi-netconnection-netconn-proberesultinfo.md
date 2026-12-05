---
title: "NetConn_ProbeResultInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-proberesultinfo
fileName: capi-netconnection-netconn-proberesultinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# NetConn_ProbeResultInfo

```
typedef struct NetConn_ProbeResultInfo {...} NetConn_ProbeResultInfo
```

#### 概述

定义探测结果信息。

**起始版本：** 20

**相关模块：** [NetConnection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection)

**所在头文件：** [net_connection_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t lossRate | 丢包率，百分制，值100表示100%丢包；50表示50%丢包。 |
| uint32_t rtt[NETCONN_MAX_RTT_NUM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#宏定义) | 时延结果（单位：ms），包含最小、最大、平均、标准差。 |
