---
title: "@ohos.security.CryptoExtensionAbility (Key Extension Ability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoextensionability
fileName: js-apis-cryptoextensionability
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > ArkTS APIs"
updated: "2026-12-02 12:01:26"
---
# @ohos.security.CryptoExtensionAbility (Key Extension Ability)

Provides the external key extension abilities, including resource management, PIN authentication management, cryptographic operations, and common operations.

Functions and restrictions of **ExtensionAbility**:

1. Device management: A single ExtensionAbility implementation supports a maximum of 10 UKey connections.
2. Handle management: Application-based handle resource management is supported for the same UKey resource (for example, the keys in a container).
  - Multiple HarmonyOS applications can open the same UKey key resource. For example, after HarmonyOS application 1 opens container A, HarmonyOS application 2 can also open container A.
  - Multiple HarmonyOS applications can operate the same UKey key resource. For example, after HarmonyOS application 1 performs private key signing on container A, HarmonyOS application 2 can also perform private key signing on container A after verifying the PIN. The two applications do not affect each other.
3. Key session management: Three-segment key management is supported. Signature verification for a single signature requires the onInitSession/onUpdateSession/onFinishSession functions to be used together in three steps. In addition, session management and key session status caching are supported.
  - init: Initializes the key session and returns the session handle information.
  - update: Passes group data, performs cryptographic operations on the group data, updates the key session information, and returns the intermediate data (if any).
  - finish: Passes the last group of data, returns the key, ends the key session, and returns the final result.
4. Authentication state management: Application-based authentication state management is supported. After HarmonyOS application 1 verifies the PIN of UKey application A, if HarmonyOS application 2 needs to access UKey application A, PIN authentication is also required.
5. Certificate query: Enumeration of all certificates and query of certificates in a single container based on certificate type are supported.

**Description**

The initial APIs of this module are supported since API version 22. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Constraints

As a key management extension capability, **CryptoExtensionAbility** is subject to system control over capabilities such as network, Bluetooth, and location to reduce the security attack surface and ensure proper implementation. References to some modules are not supported. For details, see [Appendix](#appendix).

#### Modules to Import

```
import { huks, huksExternalCrypto, CryptoExtensionAbility } from '@kit.UniversalKeystoreKit';
```

#### HuksCryptoExtensionResultCode

Enumerates the values of **resultCode** in [HuksCryptoExtensionResult](#hukscryptoextensionresult).

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

| Name | Value | Description |
| --- | --- | --- |
| HUKS_CRYPTO_EXTENSION_ERR_EXTENSION_FAIL | 34800000 | Key extension error. Possible causes: 1. Invalid input parameters. 2. An unrecoverable error state occurs in the key extension. |
| HUKS_CRYPTO_EXTENSION_ERR_UKEY_NOT_EXIST | 34800001 | The UKey does not exist. Possible causes: 1. The UKey has been removed. 2. The key extension is in an incorrect UKey state. |
| HUKS_CRYPTO_EXTENSION_ERR_UKEY_DRIVER_FAIL | 34800002 | An unknown error occurs in the UKey driver. |
| HUKS_CRYPTO_EXTENSION_ERR_PIN_NO_AUTH | 34800003 | The UKey PIN is not authenticated. Authenticate the UKey PIN first by calling [onAuthUkeyPin](#onauthukeypin). |
| HUKS_CRYPTO_EXTENSION_ERR_HANDLE_NOT_EXIST | 34800004 | The handle does not exist. Possible causes: 1. Invalid handle. 2. The HUKS service and key extension states are inconsistent. The handle held by the HUKS service fails to be released due to an exception. |
| HUKS_CRYPTO_EXTENSION_ERR_HANDLE_UNAVAILABLE | 34800005 | The handle is unavailable. Possible causes: The key extension and UKey states are inconsistent. |
| HUKS_CRYPTO_EXTENSION_ERR_PIN_INCORRECT | 34800006 | Incorrect UKey PIN. Check the entered PIN. |
| HUKS_CRYPTO_EXTENSION_ERR_PIN_LOCKED | 34800007 | The UKey PIN is locked. Possible cause: The PIN has been entered incorrectly too many times. |

#### HuksCryptoExtensionCertInfo

Defines the elements in the **certs** array of [HuksCryptoExtensionResult](#hukscryptoextensionresult).

**System capability**: SystemCapability.Security.Huks.CryptoExtension

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| purpose | [certificateManager.CertificatePurpose](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-certmanager#certificatepurpose22) | No | No | Purpose of the key corresponding to the certificate chain. |
| resourceId | string | No | No | Resource ID, in JSON format, which can be mapped to a resource in the UKey. |
| cert | Uint8Array | No | No | Certificate. |

#### HuksCryptoExtensionResult

Defines the common return value types of APIs.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| resultCode | number | No | No | Error code. |
| handle | string | No | Yes | Resource handle. |
| authState | number | No | Yes | Authentication state. |
| retryCount | number | No | Yes | Number of remaining PIN authentication attempts. If the value is **0**, there are no remaining attempts. |
| certs | Array<[HuksCryptoExtensionCertInfo](#hukscryptoextensioncertinfo)> | No | Yes | Certificate. |
| property | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> | No | Yes | Property. |
| outData | Uint8Array | No | Yes | Returned data. |
| resourceId | string | No | Yes | Returned resource ID. The default value is empty. **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |
| errInfo | [huksExternalCrypto.HuksExternalErrorInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalerrorinfo) | No | Yes | Detailed error information returned. The default value is **{0,""}**. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. |

#### HuksCryptoExtensionParam

Defines the key extension operation parameter, which is used to specify the property tag and corresponding value of the operation.

**Since:** 26.0.0

**System capability:** SystemCapability.Security.Huks.CryptoExtension

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| tag | [huksExternalCrypto.HuksExternalCryptoTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) \| [huks.HuksTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukstag) \| number | No | No | Tag. |
| value | boolean \| number \| bigint \| Uint8Array | No | No | Value corresponding to the tag. |

#### HuksCryptoExtensionParams

Defines the key extension operation parameter set, which is used to pass the properties and input data required for the operation.

**Since:** 26.0.0

**System capability:** SystemCapability.Security.Huks.CryptoExtension

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| properties | [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | No | No | Properties, used to store an array of **HuksCryptoExtensionParam**. The default value is **undefined**. |
| inData | Uint8Array | No | Yes | Input data. The default value is **undefined**. |

#### CryptoExtensionAbility

Provides the key extension capabilities, including API description required for external key management extension, such as enabling/disabling resources, PIN authentication management, key session operations, certificate management, key generation and import, and common operations. The driver vendor needs to inherit **CryptoExtensionAbility** and implement related APIs. After the capabilities are registered using [registerProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoregisterprovider), HUKS and certificate management open the corresponding key management extension capabilities to applications.

**CryptoExtensionAbility** can isolate the implementation differences of different UKey driver vendors.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

#### onOpenResource

onOpenResource(resourceId: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Opens the UKey key resource based on the **resourceId** parameter. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| resourceId | string | Yes | Resource ID. |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, **resultCode** is **0** and handle contains the resource handle information. If the call fails, **resultCode** contains the error code. Possible error code values: **34800000**: Key extension error. **34800001**: The UKey does not exist. **34800002**: UKey driver error. **34800004**: The handle does not exist. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onOpenResource(resourceId: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Parse resourceId, open the underlying handle, and map it to a new handle for return.
    let result: HuksCryptoExtensionResult = {
      resultCode: 0,
      handle: "test handle"
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onCloseResource

onCloseResource(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Closes the key resource of a UKey based on the **handle** parameter. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Session handle. |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, **resultCode** is **0**, indicating that the resource is closed successfully. If the call fails, **resultCode** contains the error code. Possible error code values: 34800000 Key extension error. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 The handle is unavailable. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onCloseResource(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Close the handle. If the underlying handle needs to be closed, close it.
    const result: HuksCryptoExtensionResult = {
        resultCode: 0,
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onGetProperty

onGetProperty(handle: string, propertyId: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Obtains the property based on the **handle** and **propertyId** parameters. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle. |
| propertyId | string | Yes | Property name for the search operation, which is the SKF API name defined in GMT 0016-2023. The service needs to be adapted to the API name. |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. When the call succeeds, **resultCode** is **0**, and the **property** member of **HuksCryptoExtensionResult** is non-empty, including the obtained property carried by the [HUKS_EXT_CRYPTO_TAG_EXTRA_DATA](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. On call failure, **resultCode** carries error code information. Possible error codes: 34800000 key extension error. 34800002 UKey driver error. 34800003 UKey PIN unauthenticated. 34800004 handle does not exist. 34800005 handle unavailable. 34800007 UKey PIN locked. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onGetProperty(handle: string, propertyId: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Execute the related function based on propertyId. The function parameters are obtained from params. The output data is encapsulated in the property field of the return value and carried by HUKS_EXT_CRYPTO_TAG_EXTRA_DATA.
    const emptyArray: Array<huksExternalCrypto.HuksExternalCryptoParam> = [];
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      property: emptyArray
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onSetProperty

onSetProperty(handle: string, propertyId: string, params: HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Sets the property based on the **handle** and **propertyId** parameters. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle. |
| propertyId | string | Yes | Property name for the setting operation. You are advised to use the name of the corresponding SKF API defined in GMT 0016-2023 as the property ID. |
| params | [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Passed parameter, which includes the operation parameters related to **propertyId**. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise object. When the call succeeds, **resultCode** is 0, indicating that the property is set successfully. When the call fails, **resultCode** carries error code information. Possible error codes: 34800000 Key extension error. Possible cause: 1. Invalid input parameter. 2. The key extension encounters an unresolvable error state. 34800002 UKey driver error. 34800003 The UKey PIN is unauthenticated. Authenticate the UKey PIN first. 34800004 The handle does not exist. Possible cause: 1. Invalid handle. 2. The states of the HUKS service and the key extension are inconsistent. Due to an exception, the handle held by the HUKS service is not released. 34800005 The handle is unavailable. Possible cause: The states of the key extension and the UKey are inconsistent. 34800007 The UKey PIN is locked. Possible cause: The PIN is entered incorrectly too many times. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onSetProperty(handle: string, propertyId: string, params: HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Perform related setting operations based on propertyId. The operation parameters are obtained from params.
    const result: HuksCryptoExtensionResult = {
      resultCode: 0
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onAuthUkeyPin

onAuthUkeyPin(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Requests the UKey PIN authentication. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle. |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise object. When the call succeeds, **resultCode** is **0** and **authState** is not **0**, indicating that the authentication request succeeds. When the call fails, **resultCode** carries the error code information. Possible error codes: 34800000 key extension error. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 Handle unavailable. 34800006 UKey PIN code error. 34800007 UKey PIN locked. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onAuthUkeyPin(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Perform PIN authentication and maintain the PIN authentication state of the application.
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      authState: 1
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onGetUkeyPinAuthState

onGetUkeyPinAuthState(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Obtains the PIN authentication state of a UKey. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle. |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, **resultCode** is **0**, and the **authState** of **HuksCryptoExtensionResult** contains the obtained PIN authentication state. If the call fails, **resultCode** contains the error code. Possible error code values: 34800000 Key extension error. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 The handle is unavailable. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onGetUkeyPinAuthState(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Query the PIN authentication state.
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      authState: 1
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onClearUkeyPinAuthState

onClearUkeyPinAuthState(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Clears the PIN authentication state of the application. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Session handle. |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, **resultCode** is **0**, indicating that the PIN authentication state is cleared successfully. If the call fails, **resultCode** contains the error code. Possible error code values: 34800000 Key extension error. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 The handle is unavailable. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onClearUkeyPinAuthState(handle: string, params: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    const result: HuksCryptoExtensionResult = {
      resultCode: 0
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onInitSession

onInitSession(handle: string, params: huks.HuksOptions | HuksCryptoExtensionParams): Promise<HuksCryptoExtensionResult>

Initializes a key session. (The first operation of the Init-Update-Finish process.) This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle. |
| params | [huks.HuksOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksoptions) \| [HuksCryptoExtensionParams](#hukscryptoextensionparams) | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. When the call succeeds, **resultCode** is **0** and **handle** is a non-empty member. When the call fails, **resultCode** carries error code information. Possible error codes: 34800000 key extension error. 34800002 UKey driver error. 34800003 UKey PIN unauthenticated. 34800004 Handle does not exist. 34800005 Handle unavailable. 34800007 UKey PIN locked. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huks, HuksCryptoExtensionParams, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onInitSession(handle: string, params: huks.HuksOptions | HuksCryptoExtensionParams): Promise<HuksCryptoExtensionResult> {
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      handle: "test handle"
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onUpdateSession

onUpdateSession(initHandle: string, params: huks.HuksOptions | HuksCryptoExtensionParams): Promise<HuksCryptoExtensionResult>

Updates a key session. (The second operation of the Init-Update-Finish process.) This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| initHandle | string | Yes | Resource handle. |
| params | [huks.HuksOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksoptions) \| [HuksCryptoExtensionParams](#hukscryptoextensionparams) | Yes | Passed parameter. The application identity is carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. When the call succeeds, **resultCode** is **0**. When the call fails, **resultCode** carries error code information. Possible error codes: 34800000 Key extension error. 34800002 UKey driver error. 34800003 UKey PIN unauthenticated. 34800004 Handle does not exist. 34800005 Handle unavailable. 34800007 UKey PIN locked. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huks, HuksCryptoExtensionParams, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onUpdateSession(initHandle: string, params: huks.HuksOptions | HuksCryptoExtensionParams): Promise<HuksCryptoExtensionResult> {
    let outBuffer: Uint8Array = new Uint8Array(1024);
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      outData: outBuffer
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onFinishSession

onFinishSession(initHandle: string, params: huks.HuksOptions | HuksCryptoExtensionParams): Promise<HuksCryptoExtensionResult>

Ends a key session. (The last operation of the Init-Update-Finish process.) This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| initHandle | string | Yes | Resource handle. |
| params | [huks.HuksOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksoptions) \| [HuksCryptoExtensionParams](#hukscryptoextensionparams) | Yes | Passed parameter. The application identity can be carried by the [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) parameter. It also includes algorithm parameters (algorithm type, padding mode, etc.). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. When the call succeeds, **resultCode** is **0**. When the call fails, **resultCode** carries error code information. Possible error codes: 34800000 Key extension error. 34800002 UKey driver error. 34800003 UKey PIN unauthenticated. 34800004 Handle does not exist. 34800005 Handle unavailable. 34800007 UKey PIN locked. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huks, HuksCryptoExtensionParams, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onFinishSession(initHandle: string, params: huks.HuksOptions | HuksCryptoExtensionParams): Promise<HuksCryptoExtensionResult> {
    let outBuffer: Uint8Array = new Uint8Array(1024);
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      outData: outBuffer
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onExportCertificate

onExportCertificate(resourceId: string, params?: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Queries the certificate of a specified resource ID. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| resourceId | string | Yes | Resource ID. It is attached to [HuksCryptoExtensionCertInfo](#hukscryptoextensioncertinfo). |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | No | Operation property. By default, a certificate of the signature type is obtained. You can also use the parameter [HUKS_EXT_CRYPTO_TAG_PURPOSE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) to specify the certificate type. Supported types include signature verification, encryption and decryption, and so on. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, **certs** contains the single certificate obtained. If the call fails, **resultCode** contains the error code. Possible error code values: 34800000 Key extension error. 34800001 The UKey does not exist. 34800002 UKey driver error. 34800004 Handle does not exist. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, CryptoExtensionAbility, HuksCryptoExtensionResult,
  HuksCryptoExtensionCertInfo, HuksCryptoExtensionParam } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onExportCertificate(resourceId: string, params?: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    const certInfoSetArray: Array<HuksCryptoExtensionCertInfo> = []
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      certs: certInfoSetArray
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onEnumCertificates

onEnumCertificates(params?: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Obtains the certificate information of all UKey devices under an extension. This API uses a promise to return the result.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | Array<[huksExternalCrypto.HuksExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoparam)> \| [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | No | Operation property. By default, a [certificate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/certmanager-overview) of the signature type is obtained. You can also use the parameter [HUKS_EXT_CRYPTO_TAG_PURPOSE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) to specify the certificate type. Supported types include signing and signature verification, encryption and decryption, and so on. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, **certs** contains all the obtained certificates. If the call fails, **resultCode** contains the error code. Possible error code values: 34800000 Key extension error. 34800001 The UKey does not exist. 34800002 UKey driver error. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huksExternalCrypto, HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult, HuksCryptoExtensionCertInfo } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onEnumCertificates(params?: Array<huksExternalCrypto.HuksExternalCryptoParam> | HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    const certInfoSetArray: Array<HuksCryptoExtensionCertInfo> = []
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      certs: certInfoSetArray
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onGetResourceId

onGetResourceId(params: HuksCryptoExtensionParam[]):Promise<HuksCryptoExtensionResult>

Obtains the resource ID of an external extension device. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Attribute parameters required for obtaining the resource ID. The mandatory tags include [HUKS_EXT_CRYPTO_TAG_RESOURCE_INFO](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) (vendor-defined resource information) and [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) (caller identity). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, **resultCode** is **0** and **resourceId** contains the resource ID. If the call fails, **resultCode** contains the error code. Possible error code values: 34800000 Key extension error. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { HuksCryptoExtensionParam, CryptoExtensionAbility, HuksCryptoExtensionResult } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onGetResourceId(params: HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      resourceId: "test resourceId"
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onImportCertificate

onImportCertificate(handle: string, params: HuksCryptoExtensionParam[], certInfo: HuksCryptoExtensionCertInfo): Promise<HuksCryptoExtensionResult>

Imports the certificate of a specified resource handle. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle of the certificate to be imported. |
| params | [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Attribute parameters required for importing the certificate. |
| certInfo | [HuksCryptoExtensionCertInfo](#hukscryptoextensioncertinfo) | Yes | Information about the certificate to be imported. The certificate type (**purpose**) must be specified. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. If the call is successful, the value of **resultCode** is **0**, indicating that the certificate is imported successfully. If the call fails, **resultCode** contains the error code information, and **errInfo** contains the detailed error information. Possible error code values: 34800000 Key extension error. 34800001 The UKey does not exist. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 The handle is unavailable. For details, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { CryptoExtensionAbility, HuksCryptoExtensionParam, HuksCryptoExtensionResult,
  HuksCryptoExtensionCertInfo } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onImportCertificate(handle: string, params: HuksCryptoExtensionParam[],
      certInfo: HuksCryptoExtensionCertInfo): Promise<HuksCryptoExtensionResult> {
    const result: HuksCryptoExtensionResult = {
      resultCode: 0
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onGenerateKeyItem

onGenerateKeyItem(handle: string, params: HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Generates a key pair in the extension device. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle of the key to be generated. |
| params | [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Attribute parameters of the key generation operation. Mandatory TAG: [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) (caller identity). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. When the call succeeds, **resultCode** is **0**, indicating that the key is generated successfully. On call failure, **resultCode** carries the error code information. Possible error codes: 34800000 Key extension error. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 Handle unavailable. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huks, CryptoExtensionAbility, HuksCryptoExtensionResult, HuksCryptoExtensionParam } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onGenerateKeyItem(handle: string, params: HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Parse optional parameters.
    let algorithm: huks.HuksKeyAlg | undefined = params.find(
      param => param.tag === huks.HuksTag.HUKS_TAG_ALGORITHM)?.value as huks.HuksKeyAlg;
    let keySize: huks.HuksKeySize | undefined = params.find(
      param => param.tag === huks.HuksTag.HUKS_TAG_KEY_SIZE)?.value as huks.HuksKeySize;
    let purpose: huks.HuksKeyPurpose | undefined = params.find(
      param => param.tag === huks.HuksTag.HUKS_TAG_PURPOSE)?.value as huks.HuksKeyPurpose;

    // If there is no input parameter, set the default value.
    if (algorithm === undefined) {
      algorithm = huks.HuksKeyAlg.HUKS_ALG_RSA; // RSA is used by default.
    }
    if (keySize === undefined) {
      keySize = huks.HuksKeySize.HUKS_RSA_KEY_SIZE_2048; // The default value is 2048 bits.
    }
    if (purpose === undefined) {
      purpose = huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_SIGN; // The default purpose is signing.
    }

    const result: HuksCryptoExtensionResult = {
      resultCode: 0
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onExportKeyItem

onExportKeyItem(handle: string, params: HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult>

Exports the public key of a specified key. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Resource handle of the public key to be exported. |
| params | [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Attribute parameters of the public key export operation. Mandatory TAG: [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) (caller identity). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. When the call succeeds, **resultCode** is **0** and **outData** carries the exported public key data. When the call fails, **resultCode** carries the error code and **errInfo** carries detailed error information. Possible error codes: 34800000 Key extension error. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 Handle unavailable. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huks, CryptoExtensionAbility, HuksCryptoExtensionResult, HuksCryptoExtensionParam } from '@kit.UniversalKeystoreKit';

export default class CryptoExtension extends CryptoExtensionAbility {
  onExportKeyItem(handle: string, params: HuksCryptoExtensionParam[]): Promise<HuksCryptoExtensionResult> {
    // Parse the optional parameters. It is recommended that the key purpose be passed.
    let purpose: huks.HuksKeyPurpose | undefined = params.find(
      param => param.tag === huks.HuksTag.HUKS_TAG_PURPOSE)?.value as huks.HuksKeyPurpose;

    // If the purpose parameter is not passed, set the default value. (The default signing purpose is recommended.)
    if (purpose === undefined) {
      purpose = huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_SIGN;
    }

    let pubKey: Uint8Array = new Uint8Array(1024);
    const result: HuksCryptoExtensionResult = {
      resultCode: 0,
      outData: pubKey
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### onImportWrappedKeyItem

onImportWrappedKeyItem(handle: string, wrappingHandle: string, params: HuksCryptoExtensionParam[], wrappedKey: Uint8Array): Promise<HuksCryptoExtensionResult>

Imports the encrypted and encapsulated key pair. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Security.Huks.CryptoExtension

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handle | string | Yes | Handle to the resource whose key is to be imported. |
| wrappingHandle | string | Yes | Key resource handle used to unwrap the imported key. |
| params | [HuksCryptoExtensionParam](#hukscryptoextensionparam)[] | Yes | Attribute parameters for the wrapped key import operation. Mandatory TAG: [HUKS_EXT_CRYPTO_TAG_UID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptotag) (caller identity). |
| wrappedKey | Uint8Array | Yes | wrapped key data. The format is defined by key extension. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[HuksCryptoExtensionResult](#hukscryptoextensionresult)> | Promise used to return the result. When the call succeeds, **resultCode** is **0**, indicating that the key is imported successfully. On call failure, **resultCode** carries the error code, and **errInfo** carries detailed error information. Possible error codes: 34800000 Key extension error. 34800002 UKey driver error. 34800004 Handle does not exist. 34800005 Handle unavailable. For the specific meaning, see [HuksCryptoExtensionResultCode](#hukscryptoextensionresultcode). |

**Example**

```
import { huks, CryptoExtensionAbility, HuksCryptoExtensionResult, HuksCryptoExtensionParam } from '@kit.UniversalKeystoreKit';
export default class CryptoExtension extends CryptoExtensionAbility {
  onImportWrappedKeyItem(handle: string, wrappingHandle: string, params: HuksCryptoExtensionParam[], wrappedKey: Uint8Array): Promise<HuksCryptoExtensionResult> {
    // Parse optional parameters.
    let algorithm: huks.HuksKeyAlg | undefined = params.find(
      param => param.tag === huks.HuksTag.HUKS_TAG_ALGORITHM)?.value as huks.HuksKeyAlg;
    let keySize: huks.HuksKeySize | undefined = params.find(
      param => param.tag === huks.HuksTag.HUKS_TAG_KEY_SIZE)?.value as huks.HuksKeySize;
    let purpose: huks.HuksKeyPurpose | undefined = params.find(
      param => param.tag === huks.HuksTag.HUKS_TAG_PURPOSE)?.value as huks.HuksKeyPurpose;

    // If there is no input parameter, set the default value.
    if (algorithm === undefined) {
      algorithm = huks.HuksKeyAlg.HUKS_ALG_RSA;
    }
    if (keySize === undefined) {
      keySize = huks.HuksKeySize.HUKS_RSA_KEY_SIZE_2048;
    }
    if (purpose === undefined) {
      purpose = huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_ENCRYPT;
    }

    const result: HuksCryptoExtensionResult = {
      resultCode: 0
    };

    // ...
    return Promise.resolve(result);
  }
}
```

#### Appendix

**CryptoExtensionAbility** does not support references to the following modules.

| Kit | Module |
| --- | --- |
| Ability Kit | [@ohos.wantAgent (WantAgent Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wantagent) |
| Ads Kit | [@ohos.advertising.AdComponent (Ad Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent) |
| Ads Kit | [@ohos.advertising.AdsServiceExtensionAbility (ExtensionAbility for Ads)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adsserviceextensionability) |
| Ads Kit | [@ohos.advertising.AutoAdComponent (Carousel Ad Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-autoadcomponent) |
| Ads Kit | [@ohos.advertising (Ads Service Framework)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising) |
| ArkUI | [@ohos.atomicservice.AtomicServiceNavigation (AtomicServiceNavigation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicenavigation) |
| ArkUI | [@ohos.atomicservice.AtomicServiceSearch (AtomicServiceSearch)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicesearch) |
| ArkUI | [@ohos.atomicservice.AtomicServiceTabs (AtomicServiceTabs)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicetabs) |
| ArkUI | [@ohos.atomicservice.AtomicServiceWeb (AtomicServiceWeb)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicserviceweb) |
| ArkUI | [@ohos.atomicservice.HalfScreenLaunchComponent (HalfScreenLaunchComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-halfscreenlaunchcomponent) |
| ArkUI | [@ohos.atomicservice.InterstitialDialogAction (InterstitialDialogAction)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-interstitialdialogaction) |
| ArkUI | [@ohos.atomicservice.NavPushPathHelper (NavPushPathHelper)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-navpushpathhelper) |
| ArkUI | [@ohos.mediaquery (Media Query)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-mediaquery) |
| ArkUI | [@ohos.PiPWindow (PiP Window)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pipwindow) |
| ArkUI | [@ohos.screenshot (Screenshot)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-screenshot) |
| ArkWeb | [@ohos.web.netErrorList (The List of ArkWeb Network Protocol Stack Errors)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-neterrorlist) |
| ArkWeb | [@ohos.web.WebNativeMessagingExtensionAbility (Web Native Messaging Extension Ability)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionability) |
| ArkWeb | [@ohos.web.WebNativeMessagingExtensionContext (Web Native Messaging Extension Context)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensioncontext) |
| ArkWeb | [@ohos.web.webNativeMessagingExtensionManager (Web Native Messaging Extension Manager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionmanager) |
| ArkWeb | [@ohos.web.webview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview) |
| Audio Kit | [@ohos.multimedia.audioHaptic (Audio-Haptic)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-audiohaptic) |
| Audio Kit | [@ohos.multimedia.avVolumePanel (Volume Panel)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel) |
| Audio Kit | [@ohos.multimedia.systemSoundManager (System Sound Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager) |
| AVSession Kit | [@ohos.multimedia.avCastPicker (AVCastPicker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker) |
| AVSession Kit | [@ohos.multimedia.avCastPickerParam (AVCastPicker Parameters)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-avcastpickerparam) |
| AVSession Kit | [@ohos.multimedia.avInputCastPicker (AVInputCastPicker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avinputcastpicker) |
| Basic Service Kit | [@ohos.pasteboard (Pasteboard)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard) |
| Basic Service Kit | [@ohos.scan (Scan)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-scan) |
| Basic Service Kit | [@ohos.screenLock (Screen Lock)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-screen-lock) |
| Basic Service Kit | [@ohos.settings (Data Item Settings)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-settings) |
| Basic Service Kit | [@ohos.wallpaper (Wallpaper)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wallpaper) |
| Calendar Kit | [@ohos.calendarManager (Calendar Manager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-calendarmanager) |
| Camera Kit | [@ohos.multimedia.cameraPicker (Camera Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camerapicker) |
| Connectivity Kit | [@ohos.bluetooth.a2dp (Bluetooth A2DP Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-a2dp) |
| Connectivity Kit | [@ohos.bluetooth.access (Bluetooth Access Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access) |
| Connectivity Kit | [@ohos.bluetooth.baseProfile (Bluetooth baseProfile Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-baseprofile) |
| Connectivity Kit | [@ohos.bluetooth.ble (Bluetooth BLE Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble) |
| Connectivity Kit | [@ohos.bluetooth.common (Bluetooth Common Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-common) |
| Connectivity Kit | [@ohos.bluetooth.connection (Bluetooth Connection Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-connection) |
| Connectivity Kit | [@ohos.bluetooth.constant (Bluetooth constant Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-constant) |
| Connectivity Kit | [@ohos.bluetooth (Bluetooth)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth) |
| Connectivity Kit | [@ohos.bluetooth.hfp (Bluetooth HFP Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-hfp) |
| Connectivity Kit | [@ohos.bluetooth.hid (Bluetooth HID Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-hid) |
| Connectivity Kit | [@ohos.bluetoothManager (Bluetooth)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetoothmanager) |
| Connectivity Kit | [@ohos.bluetooth.map (Bluetooth MAP Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-map) |
| Connectivity Kit | [@ohos.bluetooth.pan (Bluetooth PAN Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-pan) |
| Connectivity Kit | [@ohos.bluetooth.pbap (Bluetooth PBAP Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-pbap) |
| Connectivity Kit | [@ohos.bluetooth.socket (Bluetooth Socket Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-socket) |
| Connectivity Kit | [@ohos.connectedTag (Active Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-connectedtag) |
| Connectivity Kit | [@ohos.nfc.cardEmulation (Standard NFC Card Emulation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cardemulation) |
| Connectivity Kit | [@ohos.nfc.controller (standard NFC)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfccontroller) |
| Connectivity Kit | [@ohos.nfc.tag (Standard NFC-Tag)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag) |
| Connectivity Kit | [@ohos.wifi (WLAN)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifi) |
| Connectivity Kit | [@ohos.wifiext (WLAN Extension)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifiext) |
| Connectivity Kit | [@ohos.wifiManager (WLAN)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager) |
| Connectivity Kit | [@ohos.wifiManagerExt (WLAN Extension)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext) |
| Contacts Kit | [@ohos.contact (Contact)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-contact) |
| Data Protection Kit | [@ohos.dlpPermission (DLP)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-dlppermission) |
| Distributed Service Kit | [@ohos.distributedDeviceManager (Device Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributeddevicemanager) |
| Distributed Service Kit | [@ohos.distributedsched.abilityConnectionManager (Cross-Device Connection Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-abilityconnectionmanager) |
| Distributed Service Kit | [@ohos.distributedsched.linkEnhance (Enhanced Connection)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-link-enhance) |
| Distributed Service Kit | [@ohos.distributedsched.proxyChannelManager (Proxy Channel Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-proxychannelmanager) |
| DRM Kit | [@ohos.multimedia.drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm) |
| Form Kit | [@ohos.app.form.formBindingData (formBindingData)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata) |
| Form Kit | [@ohos.app.form.FormEditExtensionAbility (FormEditExtensionAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formeditextensionability) |
| Form Kit | [@ohos.app.form.FormExtensionAbility (FormExtensionAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability) |
| Form Kit | [@ohos.app.form.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo) |
| Form Kit | [@ohos.app.form.formProvider (formProvider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider) |
| Form Kit | [@ohos.app.form.LiveFormExtensionAbility (LiveFormExtensionAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-liveformextensionability) |
| Image Kit | [@ohos.multimedia.sendableImage (Image Processing Based on Sendable Objects)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendableimage) |
| Image Kit | [@ohos.multimedia.videoProcessingEngine (Video Processing Engine)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-videoprocessingengine) |
| Location Kit | [@ohos.geolocation (Geolocation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocation) |
| Location Kit | [@ohos.geoLocationManager (Geolocation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager) |
| MDM Kit | [@ohos.enterprise.accountManager (Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-accountmanager) |
| MDM Kit | [@ohos.enterprise.adminManager (Administrator Permission Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager) |
| MDM Kit | [@ohos.enterprise.applicationManager (Application Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager) |
| MDM Kit | [@ohos.enterprise.bluetoothManager (Bluetooth Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-bluetoothmanager) |
| MDM Kit | [@ohos.enterprise.browser (Browser Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-browser) |
| MDM Kit | [@ohos.enterprise.bundleManager (Bundle Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-bundlemanager) |
| MDM Kit | [@ohos.enterprise.common (Common Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-common) |
| MDM Kit | [@ohos.enterprise.deviceControl (Device Control Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-devicecontrol) |
| MDM Kit | [@ohos.enterprise.deviceInfo (Device Information Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-deviceinfo) |
| MDM Kit | [@ohos.enterprise.deviceSettings (Device Settings Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-devicesettings) |
| MDM Kit | [@ohos.enterprise.EnterpriseAdminExtensionAbility (EnterpriseAdminExtensionAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability) |
| MDM Kit | [@ohos.enterprise.locationManager (Location Service Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-locationmanager) |
| MDM Kit | [@ohos.enterprise.networkManager (Network Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-networkmanager) |
| MDM Kit | [@ohos.enterprise.restrictions (Restrictions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-restrictions) |
| MDM Kit | [@ohos.enterprise.securityManager (Security Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-securitymanager) |
| MDM Kit | [@ohos.enterprise.systemManager (System Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-systemmanager) |
| MDM Kit | [@ohos.enterprise.telephonyManager (Telephony Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-telephonymanager) |
| MDM Kit | [@ohos.enterprise.usbManager (USB Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager) |
| MDM Kit | [@ohos.enterprise.wifiManager (Wi-Fi Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-wifimanager) |
| Mechanic Kit | [@ohos.distributedHardware.mechanicManager (Mechanic Manager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-mechanicmanager) |
| Media Library Kit | [@ohos.multimedia.movingphotoview (MovingPhotoView)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview) |
| MindSpore Lite Kit | [@ohos.ai.mindSporeLite (On-device AI Framework)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-mindsporelite) |
| Network Kit | [@ohos.net.connection (Network Connection Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection) |
| Network Kit | [@ohos.net.eap (Extensible Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-eap) |
| Network Kit | [@ohos.net.ethernet (Ethernet Connection Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-ethernet) |
| Network Kit | [@ohos.net.http (Data Request)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http) |
| Network Kit | [@ohos.net.mdns (mDNS Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-mdns) |
| Network Kit | [@ohos.net.netFirewall (Network Firewall)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-netfirewall) |
| Network Kit | [@ohos.net.networkSecurity (Network Security)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-networksecurity) |
| Network Kit | [@ohos.net.policy (Network Policy Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-policy) |
| Network Kit | [@ohos.net.sharing (Network Sharing Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-sharing) |
| Network Kit | [@ohos.net.socket (Socket Connection)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-socket) Applicable versions: 22-26.0.0 |
| Network Kit | [@ohos.net.statistics (Traffic Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics) |
| Network Kit | [@ohos.net.vpn (VPN Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-vpn) |
| Network Kit | [@ohos.net.vpnExtension (Enhanced VPN Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-vpnextension) |
| Network Kit | [@ohos.net.webSocket (WebSocket Connection)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-websocket) |
| Telephony Kit | [@ohos.telephony.call (Call)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call) |
| Telephony Kit | [@ohos.telephony.data (Cellular Data)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-telephony-data) |
| Telephony Kit | [@ohos.telephony.esim (eSIM Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-esim) |
| Telephony Kit | [@ohos.telephony.observer (Telephony Status Observer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-observer) |
| Telephony Kit | [@ohos.telephony.radio (Network Search)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-radio) |
| Telephony Kit | [@ohos.telephony.sim (SIM Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim) |
| Telephony Kit | [@ohos.telephony.sms (SMS)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sms) |
| Telephony Kit | [@ohos.telephony.vcard (VCard)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vcard) |
