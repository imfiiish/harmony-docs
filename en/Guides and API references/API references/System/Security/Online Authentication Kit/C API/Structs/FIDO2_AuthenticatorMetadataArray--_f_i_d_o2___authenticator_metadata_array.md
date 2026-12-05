---
title: "FIDO2_AuthenticatorMetadataArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_metadata_array
fileName: _f_i_d_o2___authenticator_metadata_array
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:27"
---
# FIDO2_AuthenticatorMetadataArray

#### Overview

Defines the array of supported authenticators.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [number](#number) | Number of authenticators. |
| [FIDO2_AuthenticatorMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_metadata) * [authenticators](#authenticators) | Extensions supported by the authenticator. |

#### Struct Member Variable Description

#### authenticators

```
FIDO2_AuthenticatorMetadata* FIDO2_AuthenticatorMetadataArray::authenticators
```

**Description**

Extensions supported by the authenticator.

#### number

```
uint32_t FIDO2_AuthenticatorMetadataArray::number
```

**Description**

Number of authenticators.
