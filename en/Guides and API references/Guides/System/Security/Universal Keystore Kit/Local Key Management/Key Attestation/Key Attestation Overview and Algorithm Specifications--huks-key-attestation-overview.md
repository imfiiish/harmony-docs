---
title: "Key Attestation Overview and Algorithm Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-attestation-overview
fileName: huks-key-attestation-overview
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Attestation"
updated: "2026-12-02 11:53:23"
---
# Key Attestation Overview and Algorithm Specifications

HUKS provides attestation for the public keys of asymmetric key pairs.

HUKS issues a certificate for the public key of an asymmetric key pair stored in HUKS using the public key infrastructure (PKI) certificate chain technology. The certificate can prove the validity of the public key. The service can use the root CA certificate provided by the system to verify the key certificates issued by HUKS level by level to ensure that the public key and private key in the certificates are from a trusted hardware device and stored in HUKS.

- Key attestation is not supported if the caller is a system service with APL of normal. In this case, processName and APL are left empty.
- Key attestation is not supported in Emulator scenarios.
- Lite wearables do not support key attestation.
- Key attestation is available to both the keys generated and imported. The service side needs to check whether the key source meets the expectation based on the key source field in the service certificate on the server.

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

The key attestation extension field uses the ASN.1 DER standard encoding format. The data structure is defined as follows:

```
KeyAttestation ::= SEQUENCE {
  version            AttestationVersion DEFAULT v1,
  claim1             AttestationClaim,
  claim2             AttestationClaim,
  claim3             AttestationClaim,
  ... ...
}
AttestationVersion ::= INTEGER { v1(0) }
AttestationClaim ::= SEQUENCE {
  securityLevel      SecurityLevel,
  type               AttestationType,
  value              AttestationValue
}
SecurityLevel ::= INTEGER
AttestationType ::= OBJECT IDENTIFIER
AttestationValue ::= ANY -- DEFINED BY AttestationType
ApplicationIDType ::= SEQUENCE {
  type               OBJECT IDENTIFIER,
  value              OCT_STR
}
```

**AttestationClaim** types and values:

| type (OID) | Data Type of value | securityLevel | Claim Description |
| --- | --- | --- | --- |
| 1.3.6.1.4.1.2011.2.376.2.1.4 | OCT_STR | Reserved. | Challenge passed in by the application. |
| 1.3.6.1.4.1.2011.2.376.2.1.3 | ApplicationIDType | Reserved. | Application ID. |
| 1.3.6.1.4.1.2011.2.376.2.1.5 | OCT_STR | Reserved. | Key source, which is generated or imported. |
| 1.3.6.1.4.1.2011.2.376.2.2.4.8 | UTF8_STR | Reserved. | Product model, supported since API version 20. |

ApplicationIDType types and values:

| type (OID) | value |
| --- | --- |
| 1.3.6.1.4.1.2011.2.376.2.1.3.1 | Example: {appId:"xxx", bundleName:"xxx", appIdentifier:"xxx", appMode:"xxx"}, where **appIdentifier** and **appMode** are supported since API version 20. |
| 1.3.6.1.4.1.2011.2.376.2.1.3.2 | Example: {processName:"xxx", APL:"system_basic \| system_core"} APL is [Ability Privilege Level](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-concepts-in-the-permission-mechanism). |

The key attestation process is as follows:

1. The service transfers the key alias and properties to HUKS.
2. HUKS issues an X.509 certificate chain, which consists of the root CA certificate, device CA certificate, device certificate, and key certificate in sequence, for the application.
3. The certificate chain is sent to a trusted server. The server parses the certificate chain and verifies the certificate chain validity and whether a single certificate is revoked.

Currently, anonymous key attestation is provided, which will not disclose the device information, and the caller does not require any permission. Anonymous key attestation is available to all apps. To protect user device information, third-party apps can use anonymous attestation only.

Currently, emulators support anonymous certificates. The certificate used in the debugging environment is not a real device certificate. You need to note this in cloud scenarios and avoid misuse.

#### Supported Algorithms

The following table lists the supported key attestation specifications.

| Algorithm | Description | API Version |
| --- | --- | --- |
| RSA | The padding mode can be PSS or PKCS1_V1_5. | 11+ |
| ECC | - | 11+ |
| X25519 | - | 16+ |
| ED25519 | - | 16+ |
| SM2 | - | 11+ |
