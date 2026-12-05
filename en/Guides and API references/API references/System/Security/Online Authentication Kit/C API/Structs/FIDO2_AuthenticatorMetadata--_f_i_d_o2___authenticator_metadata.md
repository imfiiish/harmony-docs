---
title: "FIDO2_AuthenticatorMetadata"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_metadata
fileName: _f_i_d_o2___authenticator_metadata
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:24"
---
# FIDO2_AuthenticatorMetadata

#### Overview

Defines the authenticator metadata.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [aaguid](#aaguid) | Authenticator attestation globally unique identifier. |
| [FIDO2_Uvm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_uvm-1) [uvm](#uvm) | Supported authenticator type. |
| bool [isAvailable](#isavailable) | Indicates whether an authenticator is available. If **true** is returned, the authenticator is available. If **false** is returned, the authenticator is unavailable. |

#### Struct Member Variable Description

#### aaguid

```
Uint8Buff FIDO2_AuthenticatorMetadata::aaguid
```

**Description**

Authenticator, such as a PIN, fingerprint, or face.

#### isAvailable

```
bool FIDO2_AuthenticatorMetadata::isAvailable
```

**Description**

Indicates whether an authenticator is available. If **true** is returned, the authenticator is available. If **false** is returned, the authenticator is unavailable.

#### uvm

```
FIDO2_Uvm FIDO2_AuthenticatorMetadata::uvm
```

**Description**

Supported authenticator type.
