---
title: "FIDO2_AuthenticatorTransportArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_transport_array
fileName: _f_i_d_o2___authenticator_transport_array
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:33"
---
# FIDO2_AuthenticatorTransportArray

#### Overview

Defines the array of authenticator transports.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [transportNum](#transportnum) | Number of transports. |
| [FIDO2_AuthenticatorTransport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_authenticatortransport-1) * [transports](#transports) | Authenticator transport mode. |

#### Struct Member Variable Description

#### transportNum

```
uint32_t FIDO2_AuthenticatorTransportArray::transportNum
```

**Description**

Number of transports.

#### transports

```
FIDO2_AuthenticatorTransport* FIDO2_AuthenticatorTransportArray::transports
```

**Description**

Authenticator transport mode.
