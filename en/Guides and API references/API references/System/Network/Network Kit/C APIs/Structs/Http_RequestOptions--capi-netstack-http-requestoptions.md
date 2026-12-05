---
title: "Http_RequestOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-requestoptions
fileName: capi-netstack-http-requestoptions
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_RequestOptions

```
typedef struct Http_RequestOptions {...} Http_RequestOptions
```

#### Overview

Defines the structure of HTTP requests.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char *method | HTTP request method. |
| uint32_t priority | HTTP request priority. |
| [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers) *headers | Pointer to the HTTP request header. For details, see [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers). |
| uint32_t readTimeout | Read timeout duration. Unit: ms. |
| uint32_t connectTimeout | Connection timeout duration. Unit: ms. |
| [Http_HttpProtocol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_httpprotocol) httpProtocol | HTTP protocol. For details, see [Http_HttpProtocol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_httpprotocol). |
| [Http_Proxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-proxy) *httpProxy | Pointer to the HTTP proxy configuration, which indicates whether to use a proxy. By default, proxy is not used. For details, see [Http_Proxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-proxy). |
| const char *caPath | Certificate path. If the CA certificate path is set, the system uses the CA certificate in the specified path. Otherwise, the system uses the preset CA certificate. |
| int64_t resumeFrom | Download start position. This field can be used only for the GET method. |
| int64_t resumeTo | Download end position. This field can be used only for the GET method. |
| [Http_ClientCert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-clientcert) *clientCert | Pointer to the client certificate configuration. For details, see [Http_ClientCert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-clientcert). |
| const char *dnsOverHttps | HTTPS server for DNS resolution. |
| [Http_AddressFamilyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_addressfamilytype) addressFamily | IP address family. For details, see [Http_AddressFamilyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_addressfamilytype). |
