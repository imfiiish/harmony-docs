---
title: "NetStack_CertificatePinning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certificatepinning
fileName: capi-netstack-netstack-certificatepinning
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetStack_CertificatePinning

```
typedef struct NetStack_CertificatePinning {...} NetStack_CertificatePinning
```

#### Overview

Defines certificate pinning information.

**Since**: 12

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_ssl_c_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [NetStack_CertificatePinningKind](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-type-h#netstack_certificatepinningkind) kind | Certificate lock type. |
| [NetStack_HashAlgorithm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-type-h#netstack_hashalgorithm) hashAlgorithm | Hash algorithm. |
| char *publicKeyHash | Hash value. |
