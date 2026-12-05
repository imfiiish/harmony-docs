---
title: "General Process of Using a Key"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-use-overview
fileName: huks-key-use-overview
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Use"
updated: "2026-12-02 11:53:23"
---
# General Process of Using a Key

The key generated or imported can be used to perform the following operations to ensure data confidentiality and integrity:

- [Encryption and decryption](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-encryption-decryption-overview)
- [Signing and signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-overview)
- [Key agreement](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-agreement-overview)
- [Key encapsulation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-kem-overview)
- [Key derivation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-derivation-overview)

This section provides examples of the preceding common key operations. Secondary access control is not configured in the following examples. For details about how to configure key access control, see [HUKS Access Control Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-identity-authentication-overview).

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

#### General Development Process

HUKS operates data based on a key session. The general process is as follows:

1. (Mandatory) Initialize a key session using initSession.

You need to pass in the key alias and key operation parameters. A session handle will be returned after the initialization. The key operation parameters must contain the parameters required by the corresponding cryptographic algorithm, including the cryptographic algorithm, key size, key purpose, working mode, padding mode, digest mode, IV, NONCE, and AAD.

1. (Optional) Process data by segment using [updateSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksupdatesession9).
  Process data by segment as required by the cryptographic algorithm in use or if the data to be processed exceeds 100 KB in size. Otherwise, skip this step.
2. (Mandatory) Finish the key session using [finishSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksfinishsession9).
  Process the last data segment and finish the key session.

You can use [abortSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksabortsession9) to abort the session if an error occurs in any of the preceding steps or the current key operation data is not required.

- For devices with small memory, you are advised to split data based on the storage capability of the device and cyclically call initSession and finishSession.
- The session duration refers to the interval between the initSession and finishSession calls. When the system memory is low, the system clears the timeout sessions. Therefore, the session duration should not be too long (not more than 1 minute).
