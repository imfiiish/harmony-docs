---
title: "Http_ClientCert"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-clientcert
fileName: capi-netstack-http-clientcert
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_ClientCert

```
typedef struct Http_ClientCert {...} Http_ClientCert
```

#### Overview

Defines the client certificate sent to a remote server, which will be used by the server to verify the identity of the client.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *certPath | Path of the certificate file. |
| [Http_CertType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_certtype) type | Certificate type. The default value is **PEM**. For details, see [Http_CertType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_certtype). |
| char *keyPath | Path of the certificate key file. |
| char *keyPassword | Password of the certificate key file. |
