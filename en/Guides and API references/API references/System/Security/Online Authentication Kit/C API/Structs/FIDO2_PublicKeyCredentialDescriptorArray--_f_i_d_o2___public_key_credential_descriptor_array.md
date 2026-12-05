---
title: "FIDO2_PublicKeyCredentialDescriptorArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_descriptor_array
fileName: _f_i_d_o2___public_key_credential_descriptor_array
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# FIDO2_PublicKeyCredentialDescriptorArray

#### Overview

Defines the array of public key credential descriptors.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [allowCredentiallNum](#allowcredentiallnum) | Maximum number of credentials allowed. The maximum value is 20. |
| [FIDO2_PublicKeyCredentialDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_descriptor) * [allowCredentials](#allowcredentials) | Additional parameter list of an authentication credential. The default value is **[]**. |

#### Struct Member Variable Description

#### allowCredentiallNum

```
uint32_t FIDO2_PublicKeyCredentialDescriptorArray::allowCredentiallNum
```

**Description**

Number of allowed credentials.

#### allowCredentials

```
FIDO2_PublicKeyCredentialDescriptor* FIDO2_PublicKeyCredentialDescriptorArray::allowCredentials
```

**Description**

Additional parameter list of an authentication credential. The default value is **[]**.
