---
title: "FIDO2_PublicKeyCredentialCreationOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_creation_options
fileName: _f_i_d_o2___public_key_credential_creation_options
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyCredentialCreationOptions

#### Overview

Defines the options for credential creation.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FIDO2_PublicKeyCredentialRpEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_rp_entity) [rp](#rp) | Relying party properties provided during credential creation. |
| [FIDO2_PublicKeyCredentialUserEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_user_entity) [user](#user) | Defines the user properties provided during credential creation. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [challenge](#challenge) | Challenge value. |
| [FIDO2_CredentialCreationOptionArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___credential_creation_option_array) [pubKeyCredParams](#pubkeycredparams) | Defines the array of additional parameters of an authentication credential. |
| uint32_t [timeout](#timeout) | Maximum duration of the registration operation, in ms. The default value is 300000 (5 minutes), and the maximum value is 600000 (10 minutes). This parameter is optional. |
| [FIDO2_PublicKeyCredentialDescriptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_descriptor_array) [excludeCredentials](#excludecredentials) | List of credentials already registered with the FIDO server. The default value is **[]**. This parameter is optional. |
| [FIDO2_AuthenticatorSelectionCriteria](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_selection_criteria) [authenticatorSelection](#authenticatorselection) | Authenticator selection criteria. |
| [FIDO2_PublicKeyCredentialHintArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_hint_array) [hints](#hints) | Hints about the authentication mode. The default value is **[]**. This parameter is optional. |
| [FIDO2_AttestationConveyancePreference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_attestationconveyancepreference-1) [attestation](#attestation) | Attestation conveyance preference. The default value is **FIDO2_NONE**. Optional. |
| [FIDO2_AttestationFormatsArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___attestation_formats_array) [attestationFormats](#attestationformats) | Preference regarding the attestation statement format used by the authenticator. It is specified by the relying party. The default value is **[]**. |
| char * [extensions](#extensions) | Extensions, which must be a JSON string representing a Map<string, Object> object. The default value is empty. Optional. The maximum length is 2048 characters. |

#### Struct Member Variable Description

#### attestation

```
FIDO2_AttestationConveyancePreference FIDO2_PublicKeyCredentialCreationOptions::attestation
```

**Description**

Attestation conveyance preference. The default value is **FIDO2_NONE**. Optional.

#### attestationFormats

```
FIDO2_AttestationFormatsArray FIDO2_PublicKeyCredentialCreationOptions::attestationFormats
```

**Description**

Preference regarding the attestation statement format used by the authenticator. It is specified by the relying party. The default value is **[]**.

#### authenticatorSelection

```
FIDO2_AuthenticatorSelectionCriteria FIDO2_PublicKeyCredentialCreationOptions::authenticatorSelection
```

**Description**

Authenticator selection criteria.

#### challenge

```
Uint8Buff FIDO2_PublicKeyCredentialCreationOptions::challenge
```

**Description**

Challenge value.

#### excludeCredentials

```
FIDO2_PublicKeyCredentialDescriptorArray FIDO2_PublicKeyCredentialCreationOptions::excludeCredentials
```

**Description**

List of credentials already registered with the FIDO server. The default value is **[]**. (Optional)

#### extensions

```
char* FIDO2_PublicKeyCredentialCreationOptions::extensions
```

**Description**

Extensions, which must be a JSON string representing a Map<string, Object> object. (Optional)

#### hints

```
FIDO2_PublicKeyCredentialHintArray FIDO2_PublicKeyCredentialCreationOptions::hints
```

**Description**

Hints about the authentication mode. The default value is **[]**. (Optional)

#### pubKeyCredParams

```
FIDO2_CredentialCreationOptionArray FIDO2_PublicKeyCredentialCreationOptions::pubKeyCredParams
```

**Description**

Defines the array of additional parameters of an authentication credential.

#### rp

```
FIDO2_PublicKeyCredentialRpEntity FIDO2_PublicKeyCredentialCreationOptions::rp
```

**Description**

Relying party attributes provided during credential creation.

#### timeout

```
uint32_t FIDO2_PublicKeyCredentialCreationOptions::timeout
```

**Description**

Maximum duration of the registration operation, in ms. (Optional)

#### user

```
FIDO2_PublicKeyCredentialUserEntity FIDO2_PublicKeyCredentialCreationOptions::user
```

**Description**

Defines the user properties provided during credential creation.
