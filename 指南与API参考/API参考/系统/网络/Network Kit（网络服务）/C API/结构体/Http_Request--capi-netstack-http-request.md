---
title: "Http_Request"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-request
fileName: capi-netstack-http-request
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Http_Request

```
typedef struct Http_Request {...} Http_Request
```

#### 概述

HTTP请求结构体。

**起始版本：** 20

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_http_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t requestId | HTTP请求的ID。 |
| char *url | HTTP请求的URL。 |
| [Http_RequestOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-requestoptions) *options | HTTP请求配置，指向Http_RequestOptions的指针，参考[Http_RequestOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-requestoptions)。 |
