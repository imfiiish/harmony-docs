---
title: "FIDO2_PublicKeyCredentialDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_descriptor
fileName: _f_i_d_o2___public_key_credential_descriptor
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyCredentialDescriptor

#### Overview

Defines the credential parameters during registration or authentication.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FIDO2_PublicKeyCredentialType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_publickeycredentialtype-1) [type](#type) | Credential type. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [id](#id) | Credential identifier. |
| [FIDO2_AuthenticatorTransportArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_transport_array) [transports](#transports) | Authenticator access type array. |

#### Struct Member Variable Description

#### id

```
Uint8Buff FIDO2_PublicKeyCredentialDescriptor::id
```

**Description**

Credential identifier.

#### transports

```
FIDO2_AuthenticatorTransportArray FIDO2_PublicKeyCredentialDescriptor::transports
```

**Description**

Authenticator access type array.

#### type

```
FIDO2_PublicKeyCredentialType FIDO2_PublicKeyCredentialDescriptor::type
```

**Description**

Credential type.
