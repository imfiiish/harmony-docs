---
title: "Signing and Signature Verification Overview and Algorithm Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-overview
fileName: huks-signing-signature-verification-overview
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Use > Signing and Signature Verification"
updated: "2026-12-02 11:53:31"
---
# Signing and Signature Verification Overview and Algorithm Specifications

To ensure data integrity and non-repudiation, you can use the generated or imported key to perform signing and signature verification.

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

#### Supported Algorithms

The following table lists the supported specifications for signing and signature verification.

**Specifications for mobile phones, tablets, PCs/2-in-1 devices, TVs, and wearables**

| Algorithm/MD Algorithm/Padding Mode | Description | API Version |
| --- | --- | --- |
| RSA/SHA256/PKCS1_V1_5 RSA/SHA384/PKCS1_V1_5 RSA/SHA512/PKCS1_V1_5 RSA/SHA256/PSS RSA/SHA384/PSS RSA/SHA512/PSS | In PSS mode, the salt length can be set to the digest length or maximum length (Maximum length = Key length - Digest length - 2). For details, see [HuksRsaPssSaltLenType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksrsapsssaltlentype10). | 8+ |
| RSA/NoDigest/PKCS1_V1_5 | **TAG HuksKeyDigest.HUKS_DIGEST_NONE** must be specified with **NoDigest**. The service side hashes the plaintext and passes in the hashed data. The length of the hashed data must meet the MD algorithm specifications supported by RSA signing and signature verification. | 9+ |
| RSA/NoDigest/NoPadding | **TAG HuksKeyDigest.HUKS_DIGEST_NONE** must be specified with **NoDigest**. The plaintext length must be equal to the key length. | 20+ |
| ECC/SHA256 ECC/SHA384 ECC/SHA512 | The signature is in the ASN1 format. The ECC algorithm supports the following elliptic curve functions: P-256, P-384, and P-521. | 8+ |
| ED25519/NoDigest | **TAG HuksKeyDigest.HUKS_DIGEST_NONE** must be specified with **NoDigest**. | 8+ |
| SM2/SM3 | The signature is in the ASN1 format. | 9+ |
| SM2/NoDigest | The signature is in the ASN1 format. **TAG HuksKeyDigest.HUKS_DIGEST_NONE** must be specified with **NoDigest**. The service side hashes the plaintext using SM3 and passes in the hashed data. The length of the hashed data must meet the MD algorithm specifications supported by SM2 signing and signature verification. | 22+ |

**Specifications for lite wearables**

| Algorithm/MD Algorithm/Padding Mode | Description | API Version |
| --- | --- | --- |
| RSA/SHA256/PKCS1_V1_5 | - | 12+ |
| RSA/SHA256/PSS | - | 12+ |
| RSA/SHA1/ISO_IEC_9796_2 | Minimum data length = Key length - 21 bytes | 12+ |
| RSA/NoDigest/NoPadding | **TAG HuksKeyDigest.HUKS_DIGEST_NONE** must be specified with **NoDigest**. The plaintext length must be equal to the key length. | 20+ |

**Specifications for Wearable Devices**

| Algorithm/MD Algorithm/Padding Mode | Remarks | API Version |
| --- | --- | --- |
| RSA/SHA1/ISO_IEC_9796_2 | The key length must be an integer multiple of 8, within the range of 1,024 to 2,048 bytes (inclusive). The minimum data length equals the key length minus 21 bytes. | 16+ |

#### Signature with Authentication Information

When to use: When using a key based on authentication of the digital shield password for signing, you can select the type of signature with authentication information. In this case, 41-byte authentication information is added to the beginning of the raw data before signing. The authentication information is returned together with the signature. During signature verification, the same authentication information must be added to the raw data before the verification. The sequence from front to back is as follows:

Authentication information format: 4-byte version number, 4-byte user authentication type, 32-byte anonymous value of **AuthId**, and 1-byte indicator of whether to verify the data hash.

Note: The value of **AuthId** contains anonymized identity information. When using this API, you need to describe the purpose, retention policy, and destruction method of the anonymized data in your privacy policy.

How to use: Add the **HUKS_TAG_KEY_SECURE_SIGN_TYPE** parameter to the parameter set used for signing. For details about the parameter value, see [HuksSecureSignType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukssecuresigntype9).
