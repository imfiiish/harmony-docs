---
title: "FIDO2_AuthenticatorAttestationResponse"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_attestation_response
fileName: _f_i_d_o2___authenticator_attestation_response
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > C API > Structs"
updated: "2026-12-02 12:02:20"
---
# FIDO2_AuthenticatorAttestationResponse

#### Overview

Defines the authenticator attestation response.

**Since:** 6.0.0(20)

**Related module:** [FIDO2 (Passkey Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey)

**Header file:** [fido2_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [attestationObject](#attestationobject) | Attestation object. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [clientDataJson](#clientdatajson) | Client data, which represents the contextual bindings of the WebAuthn relying party and the client. The data includes the type, challenge, and origin. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [publicKey](#publickey) | Options of the public key credential request, represented as a byte stream. |
| [Uint8Buff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_uint8_buff) [authenticatorData](#authenticatordata) | Authenticator data, represented as a byte stream. |
| [FIDO2_Algorithm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey#fido2_algorithm-1) [publicKeyAlgorithm](#publickeyalgorithm) | Cryptographic algorithm. |
| [FIDO2_AuthenticatorTransportArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_f_i_d_o2___authenticator_transport_array) [transports](#transports) | Authenticator access type array. |

#### Struct Member Variable Description

#### attestationObject

```
Uint8Buff FIDO2_AuthenticatorAttestationResponse::attestationObject
```

**Description**

Attestation object.

#### authenticatorData

```
Uint8Buff FIDO2_AuthenticatorAttestationResponse::authenticatorData
```

**Description**

Authenticator data, represented as a byte stream.

#### clientDataJson

```
Uint8Buff FIDO2_AuthenticatorAttestationResponse::clientDataJson
```

**Description**

Client data, which represents the contextual bindings of the WebAuthn relying party and the client. The data includes the type, challenge, and origin.

#### publicKey

```
Uint8Buff FIDO2_AuthenticatorAttestationResponse::publicKey
```

**Description**

Options of the public key credential request, represented as a byte stream.

#### publicKeyAlgorithm

```
FIDO2_Algorithm FIDO2_AuthenticatorAttestationResponse::publicKeyAlgorithm
```

**Description**

Cryptographic algorithm.

#### transports

```
FIDO2_AuthenticatorTransportArray FIDO2_AuthenticatorAttestationResponse::transports
```

**Description**

Authenticator access type array.
