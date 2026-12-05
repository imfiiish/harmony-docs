---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-architecture-kit-intro
fileName: crypto-architecture-kit-intro
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit"
updated: "2026-12-02 11:52:38"
---
# About This Kit

Crypto Architecture Kit provides cryptographic functionalities, such as encryption and decryption, signing and signature verification, message authentication code (MAC) generation, hash computation, random number generation, and key derivation.

By calling the cryptographic algorithm framework service, you can ignore the differences between underlying third-party cryptographic algorithm libraries and achieve rapid development.

#### Constraints

- Crypto Architecture Kit does not support multi-thread concurrent operations.
- Crypto Architecture Kit is currently implemented based on OpenSSL.
- Crypto Architecture Kit provides most of the common algorithms. However, some algorithms and specifications, such as MD5, are not applicable to scenarios with high security requirements. Use appropriate algorithms based on service requirements.

#### Capability Scope

Crypto Architecture Kit provides the following functionalities, with algorithm specifications and development guides for your reference.

- [Key Generation and Conversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion)
- [Introduction to Encryption and Decryption](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-encryption-decryption)
- [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-sign-sig-verify-overview)
- [Key Agreement](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-overview)
- [MD](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-message-digest-overview)
- [MAC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-compute-mac-overview)
- [Random Number Generation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-random-number)
- [Key Derivation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-overview)

#### Basic Concepts

Before you get started, be sure to understand the following basic concepts:

- Symmetric key
  A symmetric key is a key used both to encrypt and decrypt data. In symmetric encryption, the sender converts information in plaintext into ciphertext using a key and certain algorithm for security purposes. The receiver converts the ciphertext into plaintext using the same key and algorithm.
- Asymmetric key
  In the asymmetric cryptography, a private and public key pair is required. The private key is used to encrypt the plaintext, and the public key is used to decrypt the ciphertext.
  The public key is public and open to anyone in the system, while the private key is private.
  For signing and signature verification, the private key is used to sign the plaintext, and the public key is used to verify the signature.

#### Emulator Support

This kit is supported on the Emulator.

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification).

#### Related Kits

Crypto Architecture Kit provides cryptographic operations, but not key management. Therefore, applications must manage their own keys. This kit is applicable to scenarios where keys are used only in memory, such as temporary session keys, or where keys are securely stored by applications.

If key management (such as key storage) is required, use [Universal Keystore Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview).
