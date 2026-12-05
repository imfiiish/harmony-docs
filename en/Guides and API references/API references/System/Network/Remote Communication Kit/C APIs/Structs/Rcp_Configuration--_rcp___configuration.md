---
title: "Rcp_Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration
fileName: _rcp___configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:24"
---
# Rcp_Configuration

#### Overview

Request configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_TransferConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_configuration) [transferConfiguration](#transferconfiguration) | Transmission configuration. |
| [Rcp_TracingConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration) [tracingConfiguration](#tracingconfiguration) | Request tracing configuration. |
| [Rcp_ProxyConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___proxy_configuration) [proxyConfiguration](#proxyconfiguration) | Proxy configuration. |
| [Rcp_DnsConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration) [dnsConfiguration](#dnsconfiguration) | DNS configuration. |
| [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration) [securityConfiguration](#securityconfiguration) | Security configuration. |
| void * [configurationPrivate](#configurationprivate) | Extended fields. |

#### Struct Member Variable Description

#### configurationPrivate

```
void* Rcp_Configuration::configurationPrivate
```

**Description**

Extended fields.

#### dnsConfiguration

```
Rcp_DnsConfiguration Rcp_Configuration::dnsConfiguration
```

**Description**

DNS configuration.

#### proxyConfiguration

```
Rcp_ProxyConfiguration Rcp_Configuration::proxyConfiguration
```

**Description**

Proxy configuration.

#### securityConfiguration

```
Rcp_SecurityConfiguration Rcp_Configuration::securityConfiguration
```

**Description**

Security configuration.

#### tracingConfiguration

```
Rcp_TracingConfiguration Rcp_Configuration::tracingConfiguration
```

**Description**

Request tracing configuration.

#### transferConfiguration

```
Rcp_TransferConfiguration Rcp_Configuration::transferConfiguration
```

**Description**

Transmission configuration.
