---
title: "NetStack_Certificates"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certificates
fileName: capi-netstack-netstack-certificates
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetStack_Certificates

```
typedef struct NetStack_Certificates {...} NetStack_Certificates
```

#### Overview

Define certificate information.

**Since**: 12

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_ssl_c_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char **content | PEM content of the certificate. |
| size_t length | Number of certificates. |
