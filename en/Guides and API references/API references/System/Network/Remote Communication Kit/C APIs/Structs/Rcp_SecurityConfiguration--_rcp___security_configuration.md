---
title: "Rcp_SecurityConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration
fileName: _rcp___security_configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_SecurityConfiguration

#### Overview

Request security configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_RemoteValidationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_remotevalidationtype) [remoteValidationType](#remotevalidationtype) | Remote end authentication method. |
| [Rcp_CertificateAuthority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___certificate_authority) [certificateAuthority](#certificateauthority) | CA used to verify the identity of a remote server. The default value is **system**, indicating that the system CA is used to verify the identity of a remote server. |
| [Rcp_ClientCertificate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___client_certificate) [certificate](#certificate) | Client certificate sent to a remote server, which will be used by the server to verify the identity of the client. |
| [Rcp_ServerAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___server_authentication) [serverAuthentication](#serverauthentication) | Server identity verification configuration. By default, identity verification is not performed. |

#### Struct Member Variable Description

#### certificate

```
Rcp_ClientCertificate Rcp_SecurityConfiguration::certificate
```

**Description**

Client certificate sent to a remote server, which will be used by the server to verify the identity of the client.

#### certificateAuthority

```
Rcp_CertificateAuthority Rcp_SecurityConfiguration::certificateAuthority
```

**Description**

CA used to verify the identity of a remote server. The default value is **system**, indicating that the system CA is used to verify the identity of a remote server.

#### remoteValidationType

```
Rcp_RemoteValidationType Rcp_SecurityConfiguration::remoteValidationType
```

**Description**

Remote end authentication method.

#### serverAuthentication

```
Rcp_ServerAuthentication Rcp_SecurityConfiguration::serverAuthentication
```

**Description**

Server identity verification configuration. By default, identity verification is not performed.
