---
title: "FIDO2_CredentialCreationOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___credential_creation_options
fileName: _f_i_d_o2___credential_creation_options
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_CredentialCreationOptions

#### Overview

Defines the credential request options.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FIDO2_CredentialMediationRequirement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_credentialmediationrequirement-1) [mediation](#mediation) | Indicates whether a given operation requires user mediation. |
| [FIDO2_PublicKeyCredentialCreationOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_creation_options) [publicKey](#publickey) | Options of the public key credential request. |

#### Struct Member Variable Description

#### mediation

```
FIDO2_CredentialMediationRequirement FIDO2_CredentialCreationOptions::mediation
```

**Description**

Indicates whether a given operation requires user mediation.

#### publicKey

```
FIDO2_PublicKeyCredentialCreationOptions FIDO2_CredentialCreationOptions::publicKey
```

**Description**

Options of the public key credential request.
