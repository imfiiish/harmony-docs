---
title: "crypto_common.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h
fileName: capi-crypto-common-h
lang: en
section: "Guides and API references > API references > System > Security > Crypto Architecture Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:24"
---
# crypto_common.h

#### **Overview**

Defines the common data structures and error codes for encryption and decryption.

**Header file**: <CryptoArchitectureKit/crypto_common.h>

**Library**: libohcrypto.so

**System capability**: SystemCapability.Security.CryptoFramework

**Since**: 12

**Related module**: [CryptoCommonApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) | Crypto_DataBlob | Defines the data used for encryption and decryption. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_Crypto_ErrCode](#oh_crypto_errcode) | OH_Crypto_ErrCode | Enumerates the error codes. |
| [Crypto_CipherMode](#crypto_ciphermode) | Crypto_CipherMode | Defines the cipher mode. |

#### Functions

| Name | Description |
| --- | --- |
| [void OH_Crypto_FreeDataBlob(Crypto_DataBlob *dataBlob)](#oh_crypto_freedatablob) | Releases the memory of BLOB. |

#### Enum Description

#### OH_Crypto_ErrCode

```
enum OH_Crypto_ErrCode
```

**Description**

Enumerates the error codes.

| Enum Item | Description |
| --- | --- |
| CRYPTO_SUCCESS = 0 | The operation succeeded. **Since:** 12 |
| CRYPTO_INVALID_PARAMS = 401 | The input parameter is invalid. **Since:** 12 |
| CRYPTO_NOT_SUPPORTED = 801 | The function or algorithm is not supported. **Since:** 12 |
| CRYPTO_MEMORY_ERROR = 17620001 | The memory operation failed. **Since:** 12 |
| CRYPTO_PARAMETER_CHECK_FAILED = 17620003 | Parameter verification failed. **Since:** 20 |
| CRYPTO_INVALID_CALL = 17620004 | Invalid function call. **Since**: 26.0.0 |
| CRYPTO_OPERTION_ERROR = 17630001 | The encryption or decryption operation failed. **Since:** 12 |

#### Crypto_CipherMode

```
enum Crypto_CipherMode
```

**Description**

Defines the cipher mode.

**Since**: 12

| Enum Item | Description |
| --- | --- |
| CRYPTO_ENCRYPT_MODE = 0 | Encryption operation. |
| CRYPTO_DECRYPT_MODE = 1 | Decryption operation. |

#### Function Description

#### OH_Crypto_FreeDataBlob()

```
void OH_Crypto_FreeDataBlob(Crypto_DataBlob *dataBlob)
```

**Description**

Releases the memory of BLOB.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *dataBlob | [in] Pointer to the data blob to be released. |
