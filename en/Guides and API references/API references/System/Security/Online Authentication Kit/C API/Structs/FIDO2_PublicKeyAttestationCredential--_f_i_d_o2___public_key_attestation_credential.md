---
title: "FIDO2_PublicKeyAttestationCredential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_attestation_credential
fileName: _f_i_d_o2___public_key_attestation_credential
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyAttestationCredential

#### Overview

Defines the registration result.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [rawId](#rawid) | Raw credential identifier. |
| [FIDO2_AuthenticatorAttestationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_attestation_response) [response](#response) | Authenticator attestation response. |
| [FIDO2_AuthenticatorAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_authenticatorattachment-1) [authenticatorAttachment](#authenticatorattachment) | Authenticator information. The value can be FIDO2_PLATFORM (platform) or FIDO2_ROAMING (roaming). The default value is **FIDO2_PLATFORM**. This parameter is optional. |
| const char * [id](#id) | Credential identifier. The requirements for the identifier are distinct for each type of credential. |
| const char * [type](#type) | Slot of the specified credential type in the API object, which specifies the type of credential represented by this object. |
| [AuthenticationExtensionsClientOutputs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_authentication_extensions_client_outputs) [clientExtensionResults](#clientextensionresults) | Client extension result. The current version does not support extensions, so the placeholder is always **NULL** and the value corresponding to the **clientExtensionResults** key must be parsed into **{}**. |

#### Struct Member Variable Description

#### authenticatorAttachment

```
FIDO2_AuthenticatorAttachment FIDO2_PublicKeyAttestationCredential::authenticatorAttachment
```

**Description**

Defines an enum of authenticator information (platform or roaming). (Optional)

#### clientExtensionResults

```
AuthenticationExtensionsClientOutputs FIDO2_PublicKeyAttestationCredential::clientExtensionResults
```

**Description**

Client extension result. The current version does not support extensions, so the placeholder is always **NULL** and the value corresponding to the **clientExtensionResults** key must be parsed into **{}**.

#### id

```
const char* FIDO2_PublicKeyAttestationCredential::id
```

**Description**

Credential identifier. The requirements for the identifier are distinct for each type of credential.

#### rawId

```
Uint8Buff FIDO2_PublicKeyAttestationCredential::rawId
```

**Description**

Raw credential identifier.

#### response

```
FIDO2_AuthenticatorAttestationResponse FIDO2_PublicKeyAttestationCredential::response
```

**Description**

Authenticator attestation response.

#### type

```
const char* FIDO2_PublicKeyAttestationCredential::type
```

**Description**

Slot of the specified credential type in the API object, which specifies the type of credential represented by this object.
