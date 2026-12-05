---
title: "FIDO2_AuthenticatorResponse"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_response
fileName: _f_i_d_o2___authenticator_response
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:28"
---
# FIDO2_AuthenticatorResponse

#### Overview

Defines the authenticator assertion response.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [authenticatorData](#authenticatordata) | Authenticator data. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [signature](#signature) | Signature. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [userHandle](#userhandle) | User handle (user ID). By default, this parameter is left empty. The length ranges from 0 to 4096 characters. This parameter is optional. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [clientDataJson](#clientdatajson) | Client data, which represents the contextual bindings of the WebAuthn relying party and the client. The data includes the type, challenge, and origin. |

#### Struct Member Variable Description

#### authenticatorData

```
Uint8Buff FIDO2_AuthenticatorResponse::authenticatorData
```

**Description**

Authenticator data.

#### clientDataJson

```
Uint8Buff FIDO2_AuthenticatorResponse::clientDataJson
```

**Description**

Client data, which represents the contextual bindings of the WebAuthn relying party and the client. The data includes the type, challenge, and origin.

#### signature

```
Uint8Buff FIDO2_AuthenticatorResponse::signature
```

**Description**

Signature information for FIDO2 authentication.

#### userHandle

```
Uint8Buff FIDO2_AuthenticatorResponse::userHandle
```

**Description**

User handle. (Optional)
