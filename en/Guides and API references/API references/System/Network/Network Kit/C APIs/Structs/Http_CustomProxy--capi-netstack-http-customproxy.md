---
title: "Http_CustomProxy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-customproxy
fileName: capi-netstack-http-customproxy
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_CustomProxy

```
typedef struct Http_CustomProxy {...} Http_CustomProxy
```

#### Overview

Defines the custom proxy configuration.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char *host | Hostname of the proxy server. If no port is explicitly set, the port defaults to 1080. |
| int32_t port | Host port. The value range is [0, 65535]. |
| const char *exclusionLists | List of the names of hosts that do not use the HTTP proxy server. The host name can be a domain name, IP address, or wildcard. |
