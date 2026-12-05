---
title: "Group Key Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview
fileName: huks-group-key-overview
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Other Operations > Group Key"
updated: "2026-12-02 11:53:32"
---
# Group Key Overview

From API version 23, HUKS supports the group key function, which is used to share keys across HAP applications developed by the same developer.

When a group ID is specified for multiple HAP applications in the configuration, the applications can share the same group of key resources. This implements secure reuse of keys in the application ecosystem of a developer, eliminating the need to repeatedly generate or manually transfer keys and simplifying the key management process in cross-application encryption scenarios.

- The group key function is supported only on mobile phones, tablets, PCs/2-in-1 devices, and wearables
- A group key is strictly limited to the HAP applications in the same group of the same developer. The group containing different developers or different groups that the same developer belongs to cannot access each other's group key, ensuring key isolation and security.

#### **Specifications**

| Local Key Operation Supported | API Version | Description |
| --- | --- | --- |
| [Key Generation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-overview) | 23+ | Supports generating group keys. |
| [Key Import](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-import-overview) | 23+ | Supports importing group keys. |
| [Encryption and decryption](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-encryption-decryption-overview) | 23+ | A group key can be used for encryption and decryption. |
| [Signing and signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-overview) | 23+ | A group key can be used for signing and signature verification. |
| [Key agreement](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-agreement-overview) | 23+ | A group key can be used for key agreement. |
| [Key derivation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-derivation-overview) | 23+ | A group key can be used for key derivation. |
| [Access control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-identity-authentication-overview) | 23+ | A group key can be used for secondary access control. |
| [HMAC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-hmac-overview) | 23+ | A group key can be used for HMAC. |
| [Key deletion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-delete-key-arkts) | 23+ | A group key can be deleted. |
| [Key attestation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-attestation-overview) | 23+ | The validity of a group key can be attested. |
| [Checking whether a key exists](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-check-key-arkts) | 23+ | You can check whether a group key exists. |
| [Key property obtaining](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-obtain-key-properties-arkts) | 23+ | You can query the properties of a group key. You can obtain **DeveloperID** and **GroupID**. |
| [Key export](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-export-key-arkts) | 23+ | A group key can be exported. |
| [Querying key aliases](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-list-aliases-arkts) | 23+ | The alias set of a group key can be queried. |
