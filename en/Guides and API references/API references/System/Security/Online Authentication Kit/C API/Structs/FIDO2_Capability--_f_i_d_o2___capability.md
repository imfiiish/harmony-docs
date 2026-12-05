---
title: "FIDO2_Capability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___capability
fileName: _f_i_d_o2___capability
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:38"
---
# FIDO2_Capability

#### Overview

Defines passkey capabilities.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FIDO2_ClientCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_clientcapability-1) [capability](#capability) | Passkey capabilities. |
| bool [isSupported](#issupported) | Indicates whether a capability is supported. The value **true** indicates yes, and the value **false** indicates no. |

#### Struct Member Variable Description

#### capability

```
FIDO2_ClientCapability FIDO2_Capability::capability
```

**Description**

Passkey capabilities.

#### isSupported

```
bool FIDO2_Capability::isSupported
```

**Description**

Indicates whether a capability is supported. The value **true** indicates yes, and the value **false** indicates no.
