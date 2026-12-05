---
title: "Key Derivation Overview and Algorithm Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-derivation-overview
fileName: huks-key-derivation-overview
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Use > Key Derivation"
updated: "2026-12-02 11:53:31"
---
# Key Derivation Overview and Algorithm Specifications

To stretch keys into longer keys or to obtain keys in the required format, you can use the HUKS APIs to derive one or more secrete keys from a key (base key) by using a pseudorandom function.

- In HUKS, only the keys managed by HUKS can be used for key derivation.
- Key derivation is not supported by lite wearables.
- Using an existing key alias as the alias of the key generated from derivation will overwrite the existing key.

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

#### Supported Algorithms

The following table lists the supported key derivation specifications.

The derived key is the key session result obtained by the service based on the three-segment mode. The service can determine whether the derived key is managed by the HUKS (that is, the key never leaves the [TEE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-concepts#tee)) or independent service management.

PBKDF2 and HKDF do not support derivation based on non-HUKS-managed keys, for example, user passwords. For details about key escrow, see [Key Import Overview and Algorithm Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-import-overview).

| Algorithm/MD | Algorithm/Length of the Base Key | Available Algorithm/Length of the Derived Key | API Version |
| --- | --- | --- | --- |
| HKDF/SHA256 | AES/192/256 | AES/128/192/256 HMAC/8-1024 SM4/128 | 8+ |
| HKDF/SHA384 | AES/256 | AES/128/192/256 HMAC/8-1024 SM4/128 | 8+ |
| HKDF/SHA512 | AES/256 | AES/128/192/256 HMAC/8-1024 SM4/128 | 8+ |
| PBKDF2/SHA256 | AES/192/256 | AES/128/192/256 HMAC/8-1024 SM4/128 | 8+ |
| PBKDF2/SHA384 | AES/256 | AES/128/192/256 HMAC/8-1024 SM4/128 | 8+ |
| PBKDF2/SHA512 | AES/256 | AES/128/192/256 HMAC/8-1024 SM4/128 | 8+ |
| Algorithm/MD | Algorithm/Length of the Derived Key | Available Algorithm/Length of the Derived Key | API Version |
| -------- | -------- | -------- | -------- |
| HMAC/SHA-256 | AES/192/256 | AES/256 HMAC/256 | 12+ |
| HMAC/SHA-384 | AES/256 | HMAC/384 | 12+ |
| HMAC/SHA-512 | AES/256 | HMAC/512 | 12+ |
| HKDF/SHA-256 | X25519/256 | X25519/256 | 12+ |
| HKDF/SHA-384 | X25519/256 | X25519/256 | 12+ |
| HKDF/SHA512 | X25519/256 | X25519/256 | 12+ |
