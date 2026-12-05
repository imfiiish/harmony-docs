---
title: "Rcp_DnsOverHttps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_over_https
fileName: _rcp___dns_over_https
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_DnsOverHttps

#### Overview

DNS over HTTPS. If this information is configured, addresses resolved by the DOH DNS server will be preferred.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char * [url](#url) | URL of the DOH server. |
| bool [skipCertificatesValidation](#skipcertificatesvalidation) | Indicates whether to skip certificate verification. The options are **true** (yes) and **false** (no). The default value is **false**. |

#### Member Variable Description

#### skipCertificatesValidation

```
bool Rcp_DnsOverHttps::skipCertificatesValidation
```

**Description**

Indicates whether to skip certificate verification. The options are **true** (yes) and **false** (no). The default value is **false**.

#### url

```
const char* Rcp_DnsOverHttps::url
```

**Description**

URL of the DOH server.
