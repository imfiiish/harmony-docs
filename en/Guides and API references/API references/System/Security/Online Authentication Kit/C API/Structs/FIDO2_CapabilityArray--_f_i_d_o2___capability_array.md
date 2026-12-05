---
title: "FIDO2_CapabilityArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___capability_array
fileName: _f_i_d_o2___capability_array
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:40"
---
# FIDO2_CapabilityArray

#### Overview

Defines the array of capabilities.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [number](#number) | Length of the capability array. |
| [FIDO2_Capability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___capability) * [capability](#capability) | Array of capabilities. |

#### Struct Member Variable Description

#### capability

```
FIDO2_Capability* FIDO2_CapabilityArray::capability
```

**Description**

Array of capabilities.

#### number

```
uint32_t FIDO2_CapabilityArray::number
```

**Description**

Length of the capability array.
