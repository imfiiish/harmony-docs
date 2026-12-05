---
title: "FIDO2_PublicKeyCredentialUserEntity"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_user_entity
fileName: _f_i_d_o2___public_key_credential_user_entity
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# FIDO2_PublicKeyCredentialUserEntity

#### Overview

Defines the user properties provided during credential creation.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [id](#id) | Credential identifier. |
| char * [displayName](#displayname) | User name displayed on the foreground. The length ranges from 0 to 512 characters. |
| char * [name](#name) | Username. The length ranges from 0 to 512 characters. |

#### Struct Member Variable Description

#### displayName

```
char* FIDO2_PublicKeyCredentialUserEntity::displayName
```

**Description**

User name displayed on the foreground.

#### id

```
Uint8Buff FIDO2_PublicKeyCredentialUserEntity::id
```

**Description**

Credential identifier.

#### name

```
char* FIDO2_PublicKeyCredentialUserEntity::name
```

**Description**

Username.
