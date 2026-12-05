---
title: "NetStack_Certificates"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-netstack-certificates
fileName: capi-netstack-netstack-certificates
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# NetStack_Certificates

```
typedef struct NetStack_Certificates {...} NetStack_Certificates
```

#### 概述

定义证书信息。

**起始版本：** 12

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_ssl_c_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ssl-c-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char **content | 证书的PEM内容。 |
| size_t length | 证书数量。 |
