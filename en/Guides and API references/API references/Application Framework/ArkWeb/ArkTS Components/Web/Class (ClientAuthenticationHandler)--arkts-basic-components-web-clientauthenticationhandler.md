---
title: "Class (ClientAuthenticationHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-clientauthenticationhandler
fileName: arkts-basic-components-web-clientauthenticationhandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:57:09"
---
# Class (ClientAuthenticationHandler)

ClientAuthenticationHandler is a class in the **Web** component that handles SSL client certificate authentication requests. When a server requests a client certificate for TLS mutual authentication, this handler is provided to the app through the onClientAuthenticationRequest event callback, allowing the app to select appropriate certificate credentials for response. For sample code, see [onClientAuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onclientauthenticationrequest9).

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 9.
- The sample effect is subject to the actual device.

#### constructor9+

constructor()

Constructs a **ClientAuthenticationHandler**.

**System capability**: SystemCapability.Web.Webview.Core

#### confirm9+

confirm(priKeyFile : string, certChainFile : string): void

Uses the specified private key and client certificate chain.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| priKeyFile | string | Yes | Full path for storing the private key file. |
| certChainFile | string | Yes | Full path for storing the certificate chain file. |

#### confirm10+

confirm(authUri : string): void

Instructs the **Web** component to use the specified credentials (obtained from the certificate management module).

The authUri parameter must be obtained from the system certificate manager, and the ohos.permission.ACCESS_CERT_MANAGER permission must be configured.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| authUri | string | Yes | Key value of the credentials. |

The following table lists the supported certificate signature algorithms and key lengths.

| Signing Algorithm | Key Length |
| --- | --- |
| SSL_SIGN_RSA_PKCS1_SHA256 | 1024 (supported since API version 18), 2048, 3072, and 4096 |
| SSL_SIGN_RSA_PKCS1_SHA384 | 1024 (supported since API version 18), 2048, 3072, and 4096 |
| SSL_SIGN_RSA_PKCS1_SHA512 | 1024 (supported since API version 18), 2048, 3072, and 4096 |
| SSL_SIGN_RSA_PSS_SHA256 | 1024 (supported since API version 18), 2048, 3072, and 4096 |
| SSL_SIGN_RSA_PSS_SHA384 | 1024 (supported since API version 18), 2048, 3072, and 4096 |
| SSL_SIGN_RSA_PSS_SHA512 | 1024 (supported since API version 18), 2048, 3072, and 4096 |
| SSL_SIGN_ECDSA_SECP256R1_SHA256 | 256 |
| SSL_SIGN_ECDSA_SECP384R1_SHA384 | 384 |
| SSL_SIGN_ECDSA_SECP521R1_SHA512 | 521 |

#### confirm22+

confirm(identity: string, credentialTypeOrCertChainFile: CredentialType | string): void

Instructs the **Web** component to use the specified credential and credential type obtained from the certificate management module.

The identity parameter must be obtained from the system certificate manager, and the ohos.permission.ACCESS_CERT_MANAGER permission must be configured.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| identity | string | Yes | Unique ID of a credential. |
| credentialTypeOrCertChainFile | [CredentialType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#credentialtype22) \| string | Yes | Credential type when the type is CredentialType; certificate chain file path when the type is string. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |

#### cancel9+

cancel(): void

Instructs the **Web** component to cancel the client certificate request event. For subsequent requests from the same host and port server, this event will not be reported again.

**System capability**: SystemCapability.Web.Webview.Core

#### ignore9+

ignore(): void

Ignores this request.

**System capability**: SystemCapability.Web.Webview.Core
