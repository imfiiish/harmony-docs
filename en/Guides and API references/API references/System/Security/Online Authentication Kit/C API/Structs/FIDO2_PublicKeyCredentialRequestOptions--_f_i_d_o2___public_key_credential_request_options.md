---
title: "FIDO2_PublicKeyCredentialRequestOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_request_options
fileName: _f_i_d_o2___public_key_credential_request_options
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyCredentialRequestOptions

#### Overview

Defines the passkey authentication request parameters.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [challenge](#challenge) | Challenge. |
| uint32_t [timeout](#timeout) | Maximum duration of the registration operation, in ms. The default value is 300000 (5 minutes), and the maximum value is 600000 (10 minutes). This parameter is optional. |
| char * [rpId](#rpid) | Relying party identifier (such as a domain name). The default value is empty. This parameter is optional. |
| [FIDO2_PublicKeyCredentialDescriptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_descriptor_array) [allowCredentials](#allowcredentials) | Additional parameter list of an authentication credential. By default, the list is empty. This parameter is optional. |
| [FIDO2_UserVerificationRequirement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_userverificationrequirement-1) [userVerification](#userverification) | Enum of user verification requirements. The default value is **FIDO2_PREFERRED**. This parameter is optional. |
| [FIDO2_PublicKeyCredentialHintArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_hint_array) [hints](#hints) | Hints about the authentication mode. The default value is **[]**. This parameter is optional. |
| char * [extensions](#extensions) | The extensions must be a JSON string representing a Map<string, Object> object. The default value is empty. Optional. The maximum length is 2048 characters. |

#### Struct Member Variable Description

#### allowCredentials

```
FIDO2_PublicKeyCredentialDescriptorArray FIDO2_PublicKeyCredentialRequestOptions::allowCredentials
```

**Description**

Additional parameter list of an authentication credential. (Optional)

#### challenge

```
Uint8Buff FIDO2_PublicKeyCredentialRequestOptions::challenge
```

**Description**

Obtains a challenge.

#### extensions

```
char* FIDO2_PublicKeyCredentialRequestOptions::extensions
```

**Description**

The extensions must be a JSON string representing a Map<string, Object> object. (Optional)

#### hints

```
FIDO2_PublicKeyCredentialHintArray FIDO2_PublicKeyCredentialRequestOptions::hints
```

**Description**

Hints about the authentication mode. The default value is **[]**. (Optional)

#### rpId

```
char* FIDO2_PublicKeyCredentialRequestOptions::rpId
```

**Description**

Relying party identifier. (Optional)

#### timeout

```
uint32_t FIDO2_PublicKeyCredentialRequestOptions::timeout
```

**Description**

Maximum duration of the authentication operation, in ms. (Optional)

#### userVerification

```
FIDO2_UserVerificationRequirement FIDO2_PublicKeyCredentialRequestOptions::userVerification
```

**Description**

Enum of user verification requirements. The default value is **FIDO2_PREFERRED**. (Optional)
