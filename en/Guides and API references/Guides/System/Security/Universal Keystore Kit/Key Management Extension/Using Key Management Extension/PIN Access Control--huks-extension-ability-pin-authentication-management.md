---
title: "PIN Access Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-pin-authentication-management
fileName: huks-extension-ability-pin-authentication-management
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Key Management Extension > Using Key Management Extension"
updated: "2026-12-02 11:53:28"
---
# PIN Access Control

A PIN (Personal Identification Number) is a security access credential in the Key Management Extension Service. The service implementer can adopt a two-factor authentication mode of "credential + PIN": the user must possess both a valid credential (such as a physical device or a virtual service session) and the correct PIN to access the key material within the service.

The PIN provides the following functions:

1. Brute-force protection: After a certain number of consecutive incorrect entries (depending on the Key Management Extension Service implementation), the PIN is automatically locked. The remaining retry count can be queried through the retryCount field in the return value of [onAuthUkeyPin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoextensionability#onauthukeypin).
2. Hardware-level security: PIN verification is completed within the Key Management Extension Service, and sensitive information does not leave the service.

The Key Management Extension Service uses resourceId to identify resources. After an ecosystem app opens a resource, if the app needs to perform a signing operation on the private key corresponding to the resourceId, it must verify the PIN first.

#### PIN Authentication Status Management

HUKS provides the following PIN authentication status management capabilities:

- **Querying the authentication status**: Starting from API version 22, you can call [getUkeyPinAuthState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptogetukeypinauthstate) to query the current PIN authentication status.
- **Clearing the authentication status**: Since API version 26.0.0, you can use [clearUkeyPinAuthState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoclearukeypinauthstate) to clear the PIN authentication status of a specified resource.

HUKS provides the PIN authentication and authentication status query capabilities. Before the PIN authentication, you can query its authentication status. If PIN authentication is required, the [certificate management for applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/certmanager-overview) needs to be started.

#### Query Authentication Status

An application can query whether PIN authentication has passed through the corresponding API.

#### How to Develop

**ArkTS API**

1. Obtain the resourceId through the [obtaining a resource ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#obtaining-a-resource-id) operation, and pass the resourceId to open the resource. For details, see [Opening and Closing Resources](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#opening-and-closing-resources).
2. Call [getUkeyPinAuthState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptogetukeypinauthstate) to verify the PIN.
3. After the operation is complete, close the resource. For details, see [Opening and Closing Resources](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#opening-and-closing-resources).

**C++ API**

1. Link the dynamic libraries in the CMake script:
  ```
  target_link_libraries(entry PUBLIC libhuks_ndk.z.so libhuks_external_crypto.z.so)
  ```
2. Obtain the resourceId through the certificate management approach in [Obtaining a Resource ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#obtaining-a-resource-id), and pass the resourceId to open the resource. For details, see [Opening and Closing Resources](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#opening-and-closing-resources).
3. Call [OH_Huks_InitExternalCryptoParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-external-crypto-api-h#oh_huks_initexternalcryptoparamset) to set specified parameters.
4. Call [OH_Huks_GetUkeyPinAuthState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-external-crypto-api-h#oh_huks_getukeypinauthstate) to obtain the PIN authentication status.
5. After the operation is complete, close the resource. For details, see [Opening and Closing Resources](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#opening-and-closing-resources).

#### Development Examples

**ArkTS API**

```
import { huksExternalCrypto } from '@kit.UniversalKeystoreKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function getUkeyPinAuthState(): Promise<huksExternalCrypto.HuksExternalPinAuthState> {
  let ret: huksExternalCrypto.HuksExternalPinAuthState =
    huksExternalCrypto.HuksExternalPinAuthState.HUKS_EXT_CRYPTO_PIN_NO_AUTH;
  try {
    /* 1. Construct the parameters for querying the PIN status. */
    const testResourceId = JSON.stringify({
      providerName: 'testProviderName',
      bundleName: 'com.example.cryptoapplication',
      abilityName: 'CryptoExtension',
      index: {
        key: 'testKey'
      } as ESObject
    });
    const extProperties: huksExternalCrypto.HuksExternalCryptoParam[] = [];

    /* 2. Call getUkeyPinAuthState. */
    await huksExternalCrypto.getUkeyPinAuthState(testResourceId, extProperties)
      .then((data) => {
        console.info(`promise: getUkeyPinAuthState success , data : ${data}`);
      }).catch((error: BusinessError) => {
        console.error(`promise: getUkeyPinAuthState failed, errCode : ${error.code}, errMsg : ${error.message}`);
      });
  } catch (error) {
    console.error('promise: getUkeyPinAuthState input arg invalid.');
  }
  return ret;
}

async function testGetUkeyPinAuthState() {
  let ret: huksExternalCrypto.HuksExternalPinAuthState = await getUkeyPinAuthState();
  if (ret != huksExternalCrypto.HuksExternalPinAuthState.HUKS_EXT_CRYPTO_PIN_AUTH_SUCCEEDED) {
    console.error('getUkeyPinAuthState failed.');
    return;
  }

  console.info('getUkeyPinAuthState success.');
}
```

**C++ API**

```
static const char *QUERY_RESOURCE_ID =
    "{\"providerName\":\"testProviderName\","
    "\"abilityName\":\"CryptoExtension\","
    "\"bundleName\":\"com.example.cryptoapplication\","
    "\"index\":{\"key\":\"testKey\"}}";

static struct OH_Huks_ExternalCryptoParam g_getPinStateParamsTest[] = {};

static napi_value GetUkeyPinAuthState(napi_env env, napi_callback_info info)
{
    struct OH_Huks_Blob g_resourceId = {
        (uint32_t)strlen(QUERY_RESOURCE_ID),
        (uint8_t *)QUERY_RESOURCE_ID
    };
    struct OH_Huks_ExternalCryptoParamSet *pinStateParamSet = nullptr;
    OH_Huks_ExternalPinAuthState authState = OH_HUKS_EXT_CRYPTO_PIN_NO_AUTH;
    OH_Huks_Result ohResult;
    do {
        ohResult = InitParamSet(&pinStateParamSet, g_getPinStateParamsTest,
            sizeof(g_getPinStateParamsTest) / sizeof(OH_Huks_ExternalCryptoParam));
        if (ohResult.errorCode != OH_HUKS_SUCCESS) {
            break;
        }
        ohResult = OH_Huks_GetUkeyPinAuthState(&g_resourceId, pinStateParamSet, &authState);
        if (ohResult.errorCode != OH_HUKS_SUCCESS) {
            break;
        }
    } while (0);
    OH_Huks_FreeExternalCryptoParamSet(&pinStateParamSet);

    napi_value ret;
    napi_create_int32(env, ohResult.errorCode, &ret);
    return ret;
}
```

#### Clear Authentication Status

After a key operation is complete or when the authentication status needs to be reset, an application can call the corresponding API to clear the PIN authentication status of a specified resource.

#### When to Use

The PIN authentication status may need to be cleared in the following scenarios:

- After a key operation is complete, the authentication status is proactively cleared to avoid residual authentication status.
- Clear the authentication status when the application exits or the user is switched.
- Reset the authentication status when it is abnormal.

#### How to Develop

1. Obtain the resourceId through the [Obtaining a Resource ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#obtaining-a-resource-id) operation, and pass the resourceId to open the resource. For details, see [Opening and Closing Resources](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#opening-and-closing-resources).
2. Call [clearUkeyPinAuthState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huksexternalcrypto#huksexternalcryptoclearukeypinauthstate) to clear the PIN authentication status.
3. After the operation is complete, close the resource. For details, see [Opening and Closing Resources](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-extension-ability-general-operation#opening-and-closing-resources).

#### Development Examples

```
import { huksExternalCrypto } from '@kit.UniversalKeystoreKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Clear the PIN authentication status.
async function clearUkeyPinAuthState(resourceId: string): Promise<void> {
  try {
    await huksExternalCrypto.clearUkeyPinAuthState(resourceId)
      .then(() => {
        console.info('promise: clearUkeyPinAuthState success.');
      }).catch((error: BusinessError) => {
        console.error(`promise: clearUkeyPinAuthState failed, errCode : ${error.code}, errMsg : ${error.message}`);
      });
  } catch (error) {
    console.error('promise: clearUkeyPinAuthState input arg invalid.');
  }
}
```
