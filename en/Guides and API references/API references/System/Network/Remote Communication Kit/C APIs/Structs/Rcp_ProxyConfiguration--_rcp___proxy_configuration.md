---
title: "Rcp_ProxyConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___proxy_configuration
fileName: _rcp___proxy_configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_ProxyConfiguration

#### Overview

Proxy configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_ProxyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_proxytype) [proxyType](#proxytype) | Proxy type used by a request. |
| [Rcp_WebProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___web_proxy) [customProxy](#customproxy) | Custom proxy configuration. For details, please refer to [Rcp_WebProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___web_proxy). |

#### Struct Member Variable Description

#### customProxy

```
Rcp_WebProxy Rcp_ProxyConfiguration::customProxy
```

**Description**

Custom proxy configuration. For details, please refer to [Rcp_WebProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___web_proxy).

#### proxyType

```
Rcp_ProxyType Rcp_ProxyConfiguration::proxyType
```

**Description**

Proxy type used by a request.
