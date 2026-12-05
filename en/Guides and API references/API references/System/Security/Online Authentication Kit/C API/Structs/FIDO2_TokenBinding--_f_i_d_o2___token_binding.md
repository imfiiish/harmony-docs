---
title: "FIDO2_TokenBinding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___token_binding
fileName: _f_i_d_o2___token_binding
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# FIDO2_TokenBinding

#### Overview

Defines the token binding protocol, which is used by the client to communicate with the relying party.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FIDO2_TokenBindingStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_tokenbindingstatus-1) [status](#status) | Token binding status of the client. |
| char * [id](#id) | Token binding identifier. Identifier. The length ranges from 0 to 512 characters. |

#### Struct Member Variable Description

#### id

```
char* FIDO2_TokenBinding::id
```

**Description**

Token binding identifier.

#### status

```
FIDO2_TokenBindingStatus FIDO2_TokenBinding::status
```

**Description**

Token binding status of the client.
