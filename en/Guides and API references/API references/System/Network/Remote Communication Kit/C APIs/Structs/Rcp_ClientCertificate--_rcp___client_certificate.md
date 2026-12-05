---
title: "Rcp_ClientCertificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___client_certificate
fileName: _rcp___client_certificate
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# Rcp_ClientCertificate

#### Overview

Client certificate sent to a remote server, which will be used by the server to verify the identity of the client.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [content](#content) | Client certificate content. The certificate file must be in PEM, DER, or P12 format. |
| char * [filePath](#filepath) | Path of the client certificate. The certificate file must be in PEM, DER, or P12 format. |
| char * [key](#key) | Name of the private key file of the client certificate. |
| char * [keyPassword](#keypassword) | Password of the private key of the client certificate. |
| [Rcp_CertType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_certtype) [type](#type) | Client certificate type. |

#### Struct Member Variable Description

#### content

```
char* Rcp_ClientCertificate::content
```

**Description**

Client certificate content. The certificate file must be in PEM, DER, or P12 format.

#### filePath

```
char* Rcp_ClientCertificate::filePath
```

**Description**

Path of the client certificate. The certificate file must be in PEM, DER, or P12 format.

#### key

```
char* Rcp_ClientCertificate::key
```

**Description**

Name of the private key file of the client certificate.

#### keyPassword

```
char* Rcp_ClientCertificate::keyPassword
```

**Description**

Password of the private key of the client certificate.

#### type

```
Rcp_CertType Rcp_ClientCertificate::type
```

**Description**

Client certificate type.
