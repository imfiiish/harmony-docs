---
title: "FIDO2_AuthenticatorSelectionCriteria"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_selection_criteria
fileName: _f_i_d_o2___authenticator_selection_criteria
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:32"
---
# FIDO2_AuthenticatorSelectionCriteria

#### Overview

Describes the authenticator selection criteria, which are specified by a WebAuthn relying party.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FIDO2_AuthenticatorAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_authenticatorattachment-1) [authenticatorAttachment](#authenticatorattachment) | Authenticator information. The value can be FIDO2_PLATFORM (platform) or FIDO2_ROAMING (roaming). The default value is **FIDO2_PLATFORM**. This parameter is optional. |
| const char * [residentKey](#residentkey) | Resident key. By default, it is left empty. This parameter is optional. |
| bool [requireResidentKey](#requireresidentkey) | Indicates whether a resident key is required. The value **true** indicates yes, and the value **false** indicates no. The default value is **false**. This parameter is optional. |
| [FIDO2_UserVerificationRequirement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_userverificationrequirement-1) [userVerification](#userverification) | Enum of user verification requirements. The default value is **FIDO2_PREFERRED**. This parameter is optional. |

#### Struct Member Variable Description

#### authenticatorAttachment

```
FIDO2_AuthenticatorAttachment FIDO2_AuthenticatorSelectionCriteria::authenticatorAttachment
```

**Description**

Defines an enum of authenticator information (platform or roaming). (Optional)

#### requireResidentKey

```
bool FIDO2_AuthenticatorSelectionCriteria::requireResidentKey
```

**Description**

Indicates whether a resident key is required. The value **true** indicates yes, and the value **false** indicates no. The default value is **false**. (Optional) When a resident key is not required, the value is set to false by default to improve compatibility.

#### residentKey

```
const char* FIDO2_AuthenticatorSelectionCriteria::residentKey
```

**Description**

Resident key. (Optional) This parameter is left empty by default.

#### userVerification

```
FIDO2_UserVerificationRequirement FIDO2_AuthenticatorSelectionCriteria::userVerification
```

**Description**

Enum of user verification requirements. The default value is **FIDO2_PREFERRED**. (Optional)
