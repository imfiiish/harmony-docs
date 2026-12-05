---
title: "net_ssl_c_type.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-type-h
fileName: capi-net-ssl-c-type-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:24"
---
# net_ssl_c_type.h

#### Overview

Defines data structures for the C APIs of the SSL/TLS certificate chain verification module.

**File to include**: <network/netstack/net_ssl/net_ssl_c_type.h>

**Library**: libnet_ssl.so

**System capability**: SystemCapability.Communication.NetStack

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [NetStack_CertBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob) | - | Certificate data structure. |
| [NetStack_CertificatePinning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certificatepinning) | NetStack_CertificatePinning | Defines certificate pinning information. |
| [NetStack_Certificates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certificates) | NetStack_Certificates | Define certificate information. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [NetStack_CertType](#netstack_certtype) | - | Certificate type enums. |
| [NetStack_CertificatePinningKind](#netstack_certificatepinningkind) | NetStack_CertificatePinningKind | Certificate pinning type enums. |
| [NetStack_HashAlgorithm](#netstack_hashalgorithm) | NetStack_HashAlgorithm | Hash algorithm enums. |

#### Enum Description

#### NetStack_CertType

```
enum NetStack_CertType
```

**Description**

Certificate type enums.

**Since**: 11

| Enum Item | Description |
| --- | --- |
| NETSTACK_CERT_TYPE_PEM = 0 | PEM certificate type. |
| NETSTACK_CERT_TYPE_DER = 1 | DER certificate type. |
| NETSTACK_CERT_TYPE_INVALID | Invalid certificate type. |

#### NetStack_CertificatePinningKind

```
enum NetStack_CertificatePinningKind
```

**Description**

Certificate pinning type enums.

**Since**: 12

| Enum Item | Description |
| --- | --- |
| PUBLIC_KEY | Public key pinning type. |

#### NetStack_HashAlgorithm

```
enum NetStack_HashAlgorithm
```

**Description**

Hash algorithm enums.

**Since**: 12

| Enum Item | Description |
| --- | --- |
| SHA_256 | Sha256. |
