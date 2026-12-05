---
title: "Rcp_ClientCertificate"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___client_certificate
fileName: _rcp___client_certificate
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:13"
---
# Rcp_ClientCertificate

#### 概述

发送到远程服务器的客户端证书，远程服务器将使用它来验证客户端的标识。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char * [content](#content) | 客户端证书内容。它应采用PEM、DER或P12格式。 |
| char * [filePath](#filepath) | 客户端证书的路径。文件的格式应为PEM、DER或P12格式。 |
| char * [key](#key) | 客户端证书私钥的文件名。 |
| char * [keyPassword](#keypassword) | 客户端证书私钥的密码。 |
| [Rcp_CertType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_certtype) [type](#type) | 客户端证书类型。 |

#### 结构体成员变量说明

#### content

```
char* Rcp_ClientCertificate::content
```

**描述**

客户端证书内容。它应采用“PEM”、“DER”或“P12”格式。

#### filePath

```
char* Rcp_ClientCertificate::filePath
```

**描述**

客户端证书的路径。文件的格式应为“PEM”、“DER”或“P12”格式。

#### key

```
char* Rcp_ClientCertificate::key
```

**描述**

客户端证书私钥的文件名。

#### keyPassword

```
char* Rcp_ClientCertificate::keyPassword
```

**描述**

客户端证书私钥的密码。

#### type

```
Rcp_CertType Rcp_ClientCertificate::type
```

**描述**

客户端证书类型。
