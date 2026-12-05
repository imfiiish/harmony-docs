---
title: "FIDO2_PublicKeyCredentialRpEntity"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_rp_entity
fileName: _f_i_d_o2___public_key_credential_rp_entity
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyCredentialRpEntity

#### Overview

Defines the relying party properties provided during credential creation.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [id](#id) | Relying party identifier. The default value is empty. The length ranges from 0 to 512 characters. |
| char * [name](#name) | Relying party name. The length ranges from 0 to 512 characters. |

#### Struct Member Variable Description

#### id

```
char* FIDO2_PublicKeyCredentialRpEntity::id
```

**Description**

Relying party identifier.

#### name

```
char* FIDO2_PublicKeyCredentialRpEntity::name
```

**Description**

Relying party name.
