---
title: "Encapsulating a Key (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-kem-arkts
fileName: huks-kem-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Use > Key Encapsulation"
updated: "2026-12-02 11:53:32"
---
# Encapsulating a Key (ArkTS)

Starting from API version 26.0.0, post-quantum encapsulation and decapsulation algorithms are supported. Taking ML-KEM-768 and ML-KEM-1024 as examples, key encapsulation and decapsulation are performed when keys are managed by HUKS. For specific scenario descriptions and supported algorithm specifications, see [Algorithms Supported for Key Encapsulation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-kem-overview#supported-algorithms).

#### Available APIs

You can refer to the API reference for details of the key encapsulation APIs: [huks.encapsulate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksencapsulate) and [huks.decapsulate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksdecapsulate).

#### Encapsulation API Parameters

During key encapsulation, the API parameters are shown in the following table:

**Encapsulation API parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| keyAlias | string | Yes | Alias of the ML-KEM public key. The key must be generated in advance through **generateKeyItem** and stored in HUKS. |
| params | [HuksParam[]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksparam) | Yes | Parameter set for the key encapsulation operation. For details, see the **params** parameter set below. |
| sharedKeyAlias | string | No | Alias for storing the shared key. When empty, the shared key is not stored and is returned to the caller; when non-empty, the shared key is stored to HUKS. |
| sharedKeyParams | [HuksParam[]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksparam) | No (required when sharedKeyAlias is non-empty) | Attribute parameter set of the shared key. For details, see the **sharedKeyParams** parameter set below. |

**params parameter set:**

| Property Name (Tag) | Property Value (Value) | Mandatory | Description |
| --- | --- | --- | --- |
| HUKS_TAG_ALGORITHM | **HUKS_ALG_ML_KEM** in the enum [HuksKeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukskeyalg). | Yes | Key Encapsulation Algorithm. |
| HUKS_TAG_AUTH_STORAGE_LEVEL | Enum [HuksAuthStorageLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksauthstoragelevel11). Values: **HUKS_AUTH_STORAGE_LEVEL_DE** (accessible after device boot), **HUKS_AUTH_STORAGE_LEVEL_CE** (accessible after first unlock), **HUKS_AUTH_STORAGE_LEVEL_ECE** (accessible when unlocked). | No | Key security level. |

**sharedKeyParams parameter set (required when sharedKeyAlias is non-empty):**

| Property Name (Tag) | Property Value (Value) | Mandatory | Description |
| --- | --- | --- | --- |
| HUKS_TAG_ALGORITHM | Enum [HuksKeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukskeyalg), such as HUKS_ALG_AES. | Yes | Shared key algorithm. |
| HUKS_TAG_KEY_SIZE | Enum [HuksKeySize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukskeysize), such as HUKS_AES_KEY_SIZE_256. | Yes | Shared key size. |
| HUKS_TAG_PURPOSE | Enum [HuksKeyPurpose](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukskeypurpose), such as **HUKS_KEY_PURPOSE_ENCRYPT** \| **HUKS_KEY_PURPOSE_DECRYPT**. | Yes | Shared key purpose. |
| HUKS_TAG_KEY_OVERRIDE | Type: boolean. | No | Whether to overwrite a key with the same alias. The default value is **false**. |
| HUKS_TAG_IS_DEVICE_PASSWORD_SET | Type: boolean. | No | Whether the shared key is accessible only when a lock screen password has been set. When set to **true**, the shared key is accessible only when the user has set a lock screen password. When set to **false**, the shared key is accessible regardless of whether the user has set a lock screen password. The default value is **false**. |
| HUKS_TAG_USER_AUTH_TYPE | Enum [HuksUserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksuserauthtype9). Values: **HUKS_USER_AUTH_TYPE_FINGERPRINT**, **HUKS_USER_AUTH_TYPE_FACE**, **HUKS_USER_AUTH_TYPE_PIN**, etc. Multiple values can be selected. | No | User authentication type for the shared key. |
| HUKS_TAG_KEY_AUTH_ACCESS_TYPE | Enum [HuksAuthAccessType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksauthaccesstype9). Values: **HUKS_AUTH_ACCESS_INVALID_CLEAR_PASSWORD**, **HUKS_AUTH_ACCESS_INVALID_NEW_BIO_ENROLL**, **HUKS_AUTH_ACCESS_ALWAYS_VALID** | No | Authentication access type for the shared key. |
| HUKS_TAG_CHALLENGE_TYPE | Enum [HuksChallengeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukschallengetype9). Values: **HUKS_CHALLENGE_TYPE_NORMAL**, **HUKS_CHALLENGE_TYPE_CUSTOM**, **HUKS_CHALLENGE_TYPE_NONE** | No | Challenge type. |
| HUKS_TAG_AUTH_TIMEOUT | Type: number, in seconds. | No | Validity period of a single auth token. |

#### Decapsulation API Parameters

During key decapsulation, the API parameters are shown in the following table.

**Decapsulation API Parameter List:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| keyAlias | string | Yes | ML-KEM private key alias. The key must be generated in advance via generateKeyItem and stored in HUKS. |
| params | [HuksParam[]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksparam) | Yes | Parameter set for the key decapsulation operation. For details, see the params parameter set below. |
| encapData | Uint8Array | Yes | Encapsulated ciphertext data, provided by the outData field in the encapsulation API return result [HuksReturnResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksreturnresult9). |
| sharedKeyAlias | string | No | Shared key storage alias. If empty, the shared key is not stored and is returned to the caller. If non-empty, the shared key is stored to HUKS. |
| sharedKeyParams | [HuksParam[]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksparam) | No (Required when non-empty) | Attribute parameter set of the shared key. The parameters are the same as the **sharedKeyParams** parameter set of the encapsulation API. |

**params parameter set:**

| Property Name (Tag) | Property Value | Mandatory | Description |
| --- | --- | --- | --- |
| HUKS_TAG_ALGORITHM | Enumerated value HUKS_ALG_ML_KEM in [HuksKeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukskeyalg). | Yes | Key Decapsulation Algorithm. |
| HUKS_TAG_AUTH_STORAGE_LEVEL | Enumerated values in [HuksAuthStorageLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksauthstoragelevel11): **HUKS_AUTH_STORAGE_LEVEL_DE** (accessible after device boot), **HUKS_AUTH_STORAGE_LEVEL_CE** (accessible after first unlock), and **HUKS_AUTH_STORAGE_LEVEL_ECE** (accessible when unlocked). | No | Key security level. |

#### Encapsulation Return Result

The encapsulation API returns [HuksReturnResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksreturnresult9), whose fields are listed in the table below.

| Field Name | Type | Description |
| --- | --- | --- |
| outData | Uint8Array | Encapsulated ciphertext data. ML-KEM-768 corresponds to 784 bytes of ciphertext, and ML-KEM-1024 corresponds to 912 bytes of ciphertext. |
| sharedSecret | Uint8Array | Shared key, with a length of 32 bytes. If **sharedKeyAlias** is non-empty (the shared key is stored to HUKS), this field is empty. |

#### Constraints

- The key purpose used for key encapsulation and decapsulation must be [HUKS_KEY_PURPOSE_WRAP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukskeypurpose) (encapsulation, public key operation) and [HUKS_KEY_PURPOSE_UNWRAP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukskeypurpose) (decapsulation, private key operation), respectively.
- The shared key generated by ML-KEM has a fixed length of 32 bytes.
- When **sharedKeyAlias** is non-empty, **sharedKeyParams** must be provided and must include the necessary attributes of the shared key (algorithm, key size, and purpose).
- When **sharedKeyAlias** is non-empty, if a key with the same alias already exists and **HUKS_TAG_KEY_OVERRIDE** is not set to **true**, an error will be returned.
- Using an existing shared key alias as the encapsulation result key alias will overwrite the existing key.

#### How to Develop

**Generating a Key**

Device A and device B each generate an ML-KEM key. For details, see [Generating a Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-arkts) or [Importing a Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-import-overview).

During key generation, the key purpose must be set to **HUKS_KEY_PURPOSE_WRAP** | **HUKS_KEY_PURPOSE_UNWRAP**, the algorithm to **HUKS_ALG_ML_KEM**, and the key size to **768** or **1024**.

**Exporting a Public Key**

Device B exports the public key of the ML-KEM key. For details, see [Exporting a Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-export-key-arkts). The exported public key is in X.509 DER format.

**Encapsulating a Key**

Device A uses device B's public key to perform key encapsulation, generating ciphertext and a shared key. During encapsulation, the shared key can be stored to HUKS (when **sharedKeyAlias** is not empty) or returned to the caller (when **sharedKeyAlias** is empty).

**Decapsulating a Key**

Device B uses the private key to decapsulate the ciphertext and recover the shared key. During decapsulation, the shared key can be stored to HUKS (when **sharedKeyAlias** is not empty) or returned to the caller (when **sharedKeyAlias** is empty).

**Deleting the Key**

When a key is no longer needed, both device A and device B must delete the key. For details, see [Deleting a Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-delete-key-arkts).
