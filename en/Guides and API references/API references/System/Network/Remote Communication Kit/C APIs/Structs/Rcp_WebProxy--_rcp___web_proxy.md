---
title: "Rcp_WebProxy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___web_proxy
fileName: _rcp___web_proxy
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_WebProxy

#### Overview

Custom proxy configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char * [url](#url) | URL of the proxy server. If the port number is not set, the port 1080 will be used. |
| [Rcp_ProxyTunnelMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_proxytunnelmode) [createTunnel](#createtunnel) | Indicates when a proxy tunnel needs to be established. |
| [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions) [exclusions](#exclusions) | If [Rcp_Request.url](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#url) matches a pattern defined in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions), [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) will not go through proxy processing. |
| [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration) [securityConfiguration](#securityconfiguration) | [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration) through proxy processing. |

#### Struct Member Variable Description

#### createTunnel

```
Rcp_ProxyTunnelMode Rcp_WebProxy::createTunnel
```

**Description**

Indicates when a proxy tunnel needs to be established.

#### exclusions

```
Rcp_Exclusions Rcp_WebProxy::exclusions
```

**Description**

If [Rcp_Request.url](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#url) matches a pattern defined in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions), [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) will not go through proxy processing.

#### securityConfiguration

```
Rcp_SecurityConfiguration Rcp_WebProxy::securityConfiguration
```

**Description**

[Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration) through proxy processing.

#### url

```
const char* Rcp_WebProxy::url
```

**Description**

URL of the proxy server. If the port number is not set, the port 1080 will be used.
