---
title: "net_ssl_c.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ssl-c-h
fileName: capi-net-ssl-c-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:20"
---
# net_ssl_c.h

#### Overview

Defines data structures for the C APIs of the SSL/TLS certificate chain verification module.

**File to include**: <network/netstack/net_ssl/net_ssl_c.h>

**Library**: libnet_ssl.so

**System capability**: SystemCapability.Communication.NetStack

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [uint32_t OH_NetStack_CertVerification(const struct NetStack_CertBlob *cert, const struct NetStack_CertBlob *caCert)](#oh_netstack_certverification) | Verifies the certificate chain. |
| [int32_t OH_NetStack_GetPinSetForHostName(const char *hostname, NetStack_CertificatePinning *pin)](#oh_netstack_getpinsetforhostname) | Obtains the certificate lock information. |
| [int32_t OH_NetStack_GetCertificatesForHostName(const char *hostname, NetStack_Certificates *certs)](#oh_netstack_getcertificatesforhostname) | Obtains certificate information. |
| [void OH_Netstack_DestroyCertificatesContent(NetStack_Certificates *certs)](#oh_netstack_destroycertificatescontent) | Releases the certificate content. |
| [int32_t OH_Netstack_IsCleartextPermitted(bool *isCleartextPermitted)](#oh_netstack_iscleartextpermitted) | Boolean value indicating whether plaintext HTTP is allowed. |
| [int32_t OH_Netstack_IsCleartextPermittedByHostName(const char *hostname, bool *isCleartextPermitted)](#oh_netstack_iscleartextpermittedbyhostname) | Boolean value indicating whether host name–based plaintext HTTP is allowed. |
| [int32_t OH_Netstack_IsCleartextCfgByComponent(const char *component, bool *componentCfg)](#oh_netstack_iscleartextcfgbycomponent) | Checks whether plaintext HTTP interception is enabled. |
| [uint32_t OH_NetStack_CreateAndVerifySortedCertChain(const struct NetStack_CertBlob *cert, size_t certCount, const struct NetStack_CertBlob *caCert, const char *hostname, struct NetStack_CertBlob **outSortedChain, size_t *outSortedCount)](#oh_netstack_createandverifysortedcertchain) | Creates and verifies a certificate chain and returns the sorted certificate chain. |
| [void OH_NetStack_FreeCertChain(struct NetStack_CertBlob *certChain, size_t certCount)](#oh_netstack_freecertchain) | Releases the certificate chain memory allocated by [OH_NetStack_CreateAndVerifySortedCertChain()](#oh_netstack_createandverifysortedcertchain). |

#### Function Description

#### OH_NetStack_CertVerification()

```
uint32_t OH_NetStack_CertVerification(const struct NetStack_CertBlob *cert, const struct NetStack_CertBlob *caCert)
```

**Description**

Provides certificate chain verification APIs for external systems.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [const struct NetStack_CertBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob) *cert | Certificate to be verified. |
| [const struct NetStack_CertBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob) *caCert | Certificate specified by the user. If this parameter is left blank, the preset certificate is used for verification. |

**Returns**

| Type | Description |
| --- | --- |
| uint32_t | **0**: Success. **2305001**: Unknown error. **2305002**: Failed to obtain the issuer certificate. **2305003**: Failed to obtain the certificate revocation list (CRL). **2305004**: Failed to decrypt the certificate signature. **2305005**: Failed to decrypt the CRL signature. **2305006**: Failed to decode the issuer public key. **2305007**: Failed to sign the certificate. **2305008**: Failed to sign the CRL. **2305009**: Certificate not activated. **2305010**: Certificate expired. **2305011**: CRL not activated. **2305012**: CRL expired. **2305023**: Certificate revoked. **2305024**: Invalid certificate authority (CA). **2305027**: Untrusted certificate. |

#### OH_NetStack_GetPinSetForHostName()

```
int32_t OH_NetStack_GetPinSetForHostName(const char *hostname, NetStack_CertificatePinning *pin)
```

**Description**

Obtains the certificate lock information.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const char *hostname | Host name. |
| [NetStack_CertificatePinning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certificatepinning) *pin | Defines the certificate lock information structure. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | **0**: Success. **401**: Parameter error. **2305999**: Memory error. |

#### OH_NetStack_GetCertificatesForHostName()

```
int32_t OH_NetStack_GetCertificatesForHostName(const char *hostname, NetStack_Certificates *certs)
```

**Description**

Obtains the certificate information.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const char *hostname | Host name. |
| [NetStack_Certificates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certificates) *certs | Defines the certificate information structure. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | **0**: Success. **401**: Parameter error. **2305999**: Memory error. |

#### OH_Netstack_DestroyCertificatesContent()

```
void OH_Netstack_DestroyCertificatesContent(NetStack_Certificates *certs)
```

**Description**

Releases the certificate content.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NetStack_Certificates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certificates) *certs | Represents the certificate information. |

#### OH_Netstack_IsCleartextPermitted()

```
int32_t OH_Netstack_IsCleartextPermitted(bool *isCleartextPermitted)
```

**Description**

Boolean value indicating whether plaintext HTTP is allowed.

**Required permission**: ohos.permission.INTERNET

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| bool *isCleartextPermitted | Boolean value indicating whether plaintext HTTP is allowed. The value **true** means that plaintext HTTP is allowed, and the value **false** means the opposite. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | **0**: Success. **201**: Permission denied. **401**: Parameter error. |

#### OH_Netstack_IsCleartextPermittedByHostName()

```
int32_t OH_Netstack_IsCleartextPermittedByHostName(const char *hostname, bool *isCleartextPermitted)
```

**Description**

Boolean value indicating whether host name–based plaintext HTTP is allowed.

**Required permission**: ohos.permission.INTERNET

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| const char *hostname | Host name. |
| bool *isCleartextPermitted | Boolean value indicating whether host name–based plaintext HTTP is allowed. The value **true** means that host name–based plaintext HTTP is allowed, and the value **false** means the opposite. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | **0**: Success. **201**: Permission denied. **401**: Parameter error. |

#### OH_Netstack_IsCleartextCfgByComponent()

```
int32_t OH_Netstack_IsCleartextCfgByComponent(const char *component, bool *componentCfg);
```

**Description**

Checks whether plaintext HTTP interception is enabled.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| const char *component | Component name. The following components are supported: Network Kit and ArkWeb. |
| bool *componentCfg | Output parameter, which indicates whether plaintext HTTP interception is enabled. The value **true** indicates that plaintext HTTP interception is enabled, and the value **false** indicates the opposite. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | **0**: Success. **2100001**: Invalid parameter value. |

#### OH_NetStack_CreateAndVerifySortedCertChain()

```
uint32_t OH_NetStack_CreateAndVerifySortedCertChain(
    const struct NetStack_CertBlob *cert,
    size_t certCount,
    const struct NetStack_CertBlob *caCert,
    const char *hostname,
    struct NetStack_CertBlob **outSortedChain,
    size_t *outSortedCount)
```

**Description**

Verifies the passed-in certificate chain array and builds a sorted certificate chain from the leaf node to the root node.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [const struct NetStack_CertBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob) *cert | Array of certificates to verify. The first element (cert[0]) must be the end-entity certificate, and the remaining elements are intermediate certificates. |
| size_t certCount | Actual size of the certificate array cert to verify. |
| [const struct NetStack_CertBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob) *caCert | CA certificate specified by the user. If NULL is passed in, the system preset certificates are used for verification. |
| const char *hostname | Hostname to verify. If NULL is passed in, hostname verification is skipped. |
| [struct NetStack_CertBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob) **outSortedChain | Output parameter, the sorted certificate chain (from the leaf node to the root node). The caller must release it using [OH_NetStack_FreeCertChain()](#oh_netstack_freecertchain); otherwise, a memory leak occurs. |
| size_t *outSortedCount | Output parameter, the actual size of the sorted certificate chain outSortedChain. |

**Returns**

| Type | Description |
| --- | --- |
| uint32_t | **0**: Success. **2305001**: Unspecified error. **2305002**: Unable to obtain the issuer certificate. **2305003**: Unable to obtain the certificate revocation list (CRL). **2305004**: Unable to decrypt the certificate signature. **2305005**: Unable to decrypt the CRL signature. **2305006**: Unable to decode the issuer public key. **2305007**: Certificate signature failure. **2305008**: CRL signature failure. **2305009**: The certificate is not yet valid. **2305010**: The certificate has expired. **2305011**: The CRL is not yet valid. **2305012**: The CRL has expired. **2305018**: Self-signed certificate. **2305023**: The certificate has been revoked. **2305024**: Invalid certificate authority (CA). **2305027**: The certificate is not trusted. **2305062**: Hostname verification failed. **2305069**: Invalid certificate verification context. |

#### OH_NetStack_FreeCertChain()

```
void OH_NetStack_FreeCertChain(struct NetStack_CertBlob *certChain, size_t certCount)
```

**Description**

Releases the certificate chain memory allocated by [OH_NetStack_CreateAndVerifySortedCertChain()](#oh_netstack_createandverifysortedcertchain).

**System capability**: SystemCapability.Communication.NetStack

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [struct NetStack_CertBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-netstack-certblob) *certChain | Certificate chain returned by [OH_NetStack_CreateAndVerifySortedCertChain()](#oh_netstack_createandverifysortedcertchain). |
| size_t certCount | Actual size of the certificate chain certChain. |
