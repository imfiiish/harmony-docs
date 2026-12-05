---
title: "NetStack_CertBlob"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-netstack-certblob
fileName: capi-netstack-netstack-certblob
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# NetStack_CertBlob

```
struct NetStack_CertBlob {...}
```

#### 概述

证书数据结构体。

**起始版本：** 11

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_ssl_c_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ssl-c-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| enum [NetStack_CertType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-ssl-c-type-h#netstack_certtype) type | 证书类型。 |
| uint32_t size | 证书内容长度。单位：Byte。 |
| uint8_t *data | 证书内容。 |
