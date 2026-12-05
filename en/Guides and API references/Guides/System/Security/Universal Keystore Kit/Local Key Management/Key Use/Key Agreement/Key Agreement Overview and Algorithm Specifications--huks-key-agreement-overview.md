---
title: "Key Agreement Overview and Algorithm Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-agreement-overview
fileName: huks-key-agreement-overview
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Use > Key Agreement"
updated: "2026-12-02 11:53:31"
---
# Key Agreement Overview and Algorithm Specifications

Generally, keys cannot be directly transmitted between devices. Key agreement allows two or more parties to jointly establish a shared key in a non-secure environment. During key agreement, only the public key is transmitted, and the private key is still stored on the device, which ensures data security and confidentiality.

For the key agreement between two devices, each device generates an asymmetric key and uses the public key of the peer device and its own private key to agree on a shared key.

- Lite wearables do not support key agreement.
- Using an existing key alias as the alias of the key generated from agreement will overwrite the existing key.

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

#### Supported Algorithms

The following table lists the supported key agreement specifications.

| Algorithm | Description | Key Size | Available Algorithms | API Level |
| --- | --- | --- | --- | --- |
| ECDH | The key type must be ECC. | 256 | AES/256 HMAC/256 | 8+ |
| DH | The key type must be DH. | 2048 | AES/128/192/256 HMAC/8-1024 SM4/128 DES/64 3DES/128/192 | 8+ |
| X25519 | The key type must be X25519. | 256 | AES/256 HMAC/256 | 8+ |
