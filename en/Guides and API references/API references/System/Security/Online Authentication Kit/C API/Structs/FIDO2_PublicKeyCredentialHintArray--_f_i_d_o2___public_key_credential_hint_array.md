---
title: "FIDO2_PublicKeyCredentialHintArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_hint_array
fileName: _f_i_d_o2___public_key_credential_hint_array
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyCredentialHintArray

#### Overview

Defines the array of authentication mode hints.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [hintNum](#hintnum) | Number of authentication mode hints. |
| [FIDO2_PublicKeyCredentialHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_publickeycredentialhint-1) * [hints](#hints) | List of authentication mode hints. |

#### Struct Member Variable Description

#### hintNum

```
uint32_t FIDO2_PublicKeyCredentialHintArray::hintNum
```

**Description**

Number of authentication mode hints.

#### hints

```
FIDO2_PublicKeyCredentialHint* FIDO2_PublicKeyCredentialHintArray::hints
```

**Description**

List of authentication mode hints.
