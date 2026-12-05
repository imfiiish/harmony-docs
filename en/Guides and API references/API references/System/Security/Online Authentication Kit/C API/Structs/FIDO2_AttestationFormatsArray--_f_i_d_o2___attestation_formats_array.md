---
title: "FIDO2_AttestationFormatsArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___attestation_formats_array
fileName: _f_i_d_o2___attestation_formats_array
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:18"
---
# FIDO2_AttestationFormatsArray

#### Overview

Defines preferences regarding the attestation statement format used by the authenticator. It is an array defined by the relying party.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [attestationFormatsNum](#attestationformatsnum) | Number of parameters in **PubKeyCredParam**. The value ranges from 0 to 10. |
| char ** [attestationFormats](#attestationformats) | Additional parameter list of an authentication credential. |

#### Struct Member Variable Description

#### attestationFormats

```
char** FIDO2_AttestationFormatsArray::attestationFormats
```

**Description**

Additional parameter list of an authentication credential.

#### attestationFormatsNum

```
uint32_t FIDO2_AttestationFormatsArray::attestationFormatsNum
```

**Description**

Length of the additional parameter list of an authentication credential.
