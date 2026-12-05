---
title: "NetStack_CertificatePinning"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-netstack-certificatepinning
fileName: capi-netstack-netstack-certificatepinning
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# NetStack_CertificatePinning

```
typedef struct NetStack_CertificatePinning {...} NetStack_CertificatePinning
```

#### 概述

定义证书锁定信息。

**起始版本：** 12

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_ssl_c_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ssl-c-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [NetStack_CertificatePinningKind](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ssl-c-type-h#netstack_certificatepinningkind) kind | 证书锁定类型。 |
| [NetStack_HashAlgorithm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ssl-c-type-h#netstack_hashalgorithm) hashAlgorithm | 哈希算法。 |
| char *publicKeyHash | 哈希值。 |
