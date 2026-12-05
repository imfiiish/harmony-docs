---
title: "FIDO2_CredentialCreationOptionArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___credential_creation_option_array
fileName: _f_i_d_o2___credential_creation_option_array
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_CredentialCreationOptionArray

#### Overview

Defines the array of additional parameters of an authentication credential.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [pubKeyCredParamNum](#pubkeycredparamnum) | Number of parameters in **PubKeyCredParam**. |
| [FIDO2_PublicKeyCredentialParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_parameters) * [pubKeyCredParams](#pubkeycredparams) | Defines the additional parameters of an authentication credential. |

#### Struct Member Variable Description

#### pubKeyCredParamNum

```
uint32_t FIDO2_CredentialCreationOptionArray::pubKeyCredParamNum
```

**Description**

Number of parameters in **PubKeyCredParam**.

#### pubKeyCredParams

```
FIDO2_PublicKeyCredentialParameters* FIDO2_CredentialCreationOptionArray::pubKeyCredParams
```

**Description**

Additional parameters of an authentication credential.
