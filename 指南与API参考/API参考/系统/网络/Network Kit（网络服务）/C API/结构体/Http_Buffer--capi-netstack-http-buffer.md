---
title: "Http_Buffer"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-buffer
fileName: capi-netstack-http-buffer
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Http_Buffer

```
typedef struct Http_Buffer {...} Http_Buffer
```

#### 概述

HTTP缓存结构体。

**起始版本：** 20

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_http_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char *buffer | 缓冲区数据。 |
| uint32_t length | 缓冲区长度。单位：Byte。 |
