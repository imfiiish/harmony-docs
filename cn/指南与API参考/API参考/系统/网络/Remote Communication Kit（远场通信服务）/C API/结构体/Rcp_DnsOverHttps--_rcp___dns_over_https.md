---
title: "Rcp_DnsOverHttps"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_over_https
fileName: _rcp___dns_over_https
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# Rcp_DnsOverHttps

#### 概述

HTTPS上的DNS配置如果设置，则首选由DOH DNS服务器解析的地址。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char * [url](#url) | DOH服务器的URL。 |
| bool [skipCertificatesValidation](#skipcertificatesvalidation) | 判断是否跳过证书验证。true代表跳过，false代表不跳过，默认值为false。 |

#### 结构体成员变量说明

#### skipCertificatesValidation

```
bool Rcp_DnsOverHttps::skipCertificatesValidation
```

**描述**

判断是否跳过证书验证。true代表跳过，false代表不跳过，默认值为false。

#### url

```
const char* Rcp_DnsOverHttps::url
```

**描述**

DOH服务器的URL。
