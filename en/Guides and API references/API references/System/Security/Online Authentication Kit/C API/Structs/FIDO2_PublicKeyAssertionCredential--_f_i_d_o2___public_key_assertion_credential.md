---
title: "FIDO2_PublicKeyAssertionCredential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_assertion_credential
fileName: _f_i_d_o2___public_key_assertion_credential
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyAssertionCredential

#### Overview

Defines the authentication result.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [rawId](#rawid) | Raw credential identifier. |
| const char * [id](#id) | Credential identifier. The requirements for the identifier are distinct for each type of credential. |
| const char * [type](#type) | Slot of the specified credential type in the API object, which is returned as a JSON string. It specifies the credential type represented by this object. |
| [FIDO2_AuthenticatorResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_response) [response](#response) | Defines a struct of the authenticator assertion response. |
| [FIDO2_AuthenticatorAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_authenticatorattachment-1) [authenticatorAttachment](#authenticatorattachment) | Authenticator information (FIDO2_PLATFORM indicates the platform, and FIDO2_ROAMING indicates roaming). The default value is **FIDO2_PLATFORM**. This parameter is optional. |
| [AuthenticationExtensionsClientOutputs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_authentication_extensions_client_outputs) [clientExtensionResults](#clientextensionresults) | Client extension result. The current version does not support extensions, so the placeholder is always **NULL** and the value corresponding to the **clientExtensionResults** key must be parsed into **{}**. |

#### Struct Member Variable Description

#### authenticatorAttachment

```
FIDO2_AuthenticatorAttachment FIDO2_PublicKeyAssertionCredential::authenticatorAttachment
```

**Description**

Defines an enum of authenticator information (platform or roaming). (Optional)

#### clientExtensionResults

```
AuthenticationExtensionsClientOutputs FIDO2_PublicKeyAssertionCredential::clientExtensionResults
```

**Description**

Client extension result. The current version does not support extensions, so the placeholder is always **NULL** and the value corresponding to the **clientExtensionResults** key must be parsed into **{}**.

#### id

```
const char* FIDO2_PublicKeyAssertionCredential::id
```

**Description**

Credential identifier. The requirements for the identifier are distinct for each type of credential.

#### rawId

```
Uint8Buff FIDO2_PublicKeyAssertionCredential::rawId
```

**Description**

Raw credential identifier.

#### response

```
FIDO2_AuthenticatorResponse FIDO2_PublicKeyAssertionCredential::response
```

**Description**

Defines a struct of the authenticator assertion response.

#### type

```
const char* FIDO2_PublicKeyAssertionCredential::type
```

**Description**

Slot of the specified credential type in the API object, which is returned as a JSON string. It specifies the credential type represented by this object.
