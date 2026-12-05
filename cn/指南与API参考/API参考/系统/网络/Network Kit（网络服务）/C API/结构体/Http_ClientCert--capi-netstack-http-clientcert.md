---
title: "Http_ClientCert"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-clientcert
fileName: capi-netstack-http-clientcert
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Http_ClientCert

```
typedef struct Http_ClientCert {...} Http_ClientCert
```

#### 概述

发送到服务端的客户端证书配置，服务端将通过客户端证书校验客户端身份。

**起始版本：** 20

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_http_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char *certPath | 证书路径。 |
| [Http_CertType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h#http_certtype) type | 证书类型，默认是PEM，参考[Http_CertType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h#http_certtype)。 |
| char *keyPath | 证书密钥的路径。 |
| char *keyPassword | 证书密钥的密码。 |
