---
title: "NetStack_CertBlob"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob
fileName: capi-netstack-netstack-certblob
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetStack_CertBlob

```
struct NetStack_CertBlob {...}
```

#### Overview

Defines the certificate data structure.

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_ssl_c_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| enum [NetStack_CertType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-type-h#netstack_certtype) type | Certificate type. |
| uint32_t size | Length of the certificate content. Unit: Byte. |
| uint8_t *data | Certificate data. |
