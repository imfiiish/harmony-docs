---
title: "Rcp_ServerAuthentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___server_authentication
fileName: _rcp___server_authentication
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_ServerAuthentication

#### Overview

Server identity verification information.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___credential) [credential](#credential) | Server credential. |
| [Rcp_AuthenticationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_authenticationtype) [authenticationType](#authenticationtype) | Server identity verification type. If the type is not set, negotiation with the server is required. |

#### Struct Member Variable Description

#### authenticationType

```
Rcp_AuthenticationType Rcp_ServerAuthentication::authenticationType
```

**Description**

Server identity verification type. If the type is not set, negotiation with the server is required.

#### credential

```
Rcp_Credential Rcp_ServerAuthentication::credential
```

**Description**

Server credential.
