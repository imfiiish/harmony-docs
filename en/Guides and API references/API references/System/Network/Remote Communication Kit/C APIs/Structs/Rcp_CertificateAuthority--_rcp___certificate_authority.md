---
title: "Rcp_CertificateAuthority"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___certificate_authority
fileName: _rcp___certificate_authority
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:19"
---
# Rcp_CertificateAuthority

#### Overview

CA used to verify the identity of a remote server.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [content](#content) | A bundle of CA certificates for peer verification. The file must be in PEM format. |
| char * [filePath](#filepath) | CA certificate path for peer verification. The file must be in PEM format. |
| char * [folderPath](#folderpath) | Path to the directory storing multiple CA certificates used for peer verification. Files in this directory must be in PEM format. The file must be named with the hash of the subject name and the extension ".0". |

#### Struct Member Variable Description

#### content

```
char* Rcp_CertificateAuthority::content
```

Description

A bundle of CA certificates for peer verification. The file must be in PEM format.

#### filePath

```
char* Rcp_CertificateAuthority::filePath
```

Description

CA certificate path for peer verification. The file must be in PEM format.

#### folderPath

```
char* Rcp_CertificateAuthority::folderPath
```

Description

Path to the directory storing multiple CA certificates used for peer verification. Files in this directory must be in PEM format.

The file must be named with the hash of the subject name and the extension ".0".
