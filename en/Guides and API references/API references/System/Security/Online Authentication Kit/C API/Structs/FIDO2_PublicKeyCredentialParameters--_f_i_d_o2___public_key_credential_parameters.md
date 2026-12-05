---
title: "FIDO2_PublicKeyCredentialParameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_parameters
fileName: _f_i_d_o2___public_key_credential_parameters
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyCredentialParameters

#### Overview

Additional parameters of an authentication credential.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FIDO2_PublicKeyCredentialType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_publickeycredentialtype-1) [type](#type) | Public key credential type. |
| [FIDO2_Algorithm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_algorithm-1) [alg](#alg) | Algorithm. |

#### Struct Member Variable Description

#### alg

```
FIDO2_Algorithm FIDO2_PublicKeyCredentialParameters::alg
```

**Description**

Cryptographic algorithm used by the credential.

#### type

```
FIDO2_PublicKeyCredentialType FIDO2_PublicKeyCredentialParameters::type
```

**Description**

Public key credential type.
