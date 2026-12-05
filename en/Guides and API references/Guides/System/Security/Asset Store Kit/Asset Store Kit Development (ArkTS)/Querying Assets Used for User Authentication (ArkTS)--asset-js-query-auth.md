---
title: "Querying Assets Used for User Authentication (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-query-auth
fileName: asset-js-query-auth
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit > Asset Store Kit Development (ArkTS)"
updated: "2026-12-02 11:53:17"
---
# Querying Assets Used for User Authentication (ArkTS)

#### Available APIs

The following table describes the APIs used for querying an asset with user authentication. For more information, see the API reference.

| Asynchronous API | Synchronous API | Description |
| --- | --- | --- |
| [preQuery(query: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetprequery) | [preQuerySync(query: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetprequerysync12) | Performs preprocessing. |
| [query(query: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetquery) | [querySync(query: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetquerysync12) | Queries the asset. |
| [postQuery(handle: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetpostquery) | [postQuerySync(handle: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetpostquerysync12) | Performs postprocessing. |

The following table describes the attributes of **AssetMap** used for querying an asset with user authentication.

In the following table, the attributes **ALIAS** and those starting with **DATA_LABEL** are custom asset attributes reserved for services. These attributes are not encrypted. Therefore, do not put sensitive personal data in these attributes.

- **preQuery()** parameters
  | Attribute Name (Tag) | Value | Mandatory | Description |
  | --- | --- | --- | --- |
  | ALIAS | Type: Uint8Array Length: 1-256 bytes | No | Asset alias, which uniquely identifies an asset. |
  | ACCESSIBILITY | Type: number Value range: see [Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#accessibility) | No | Access control based on the lock screen status. |
  | REQUIRE_PASSWORD_SET | Type: boolean | No | Whether the asset is accessible only when a lock screen password is set. The value **true** means to query the asset accessible only when a lock screen password is set. The value **false** means to query the asset that can be accessed regardless of whether a lock screen password is set. |
  | AUTH_TYPE | Type: number Value range: see [AuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#authtype) | No | Type of user authentication required for accessing the asset. |
  | AUTH_VALIDITY_PERIOD | Type: number Value range: 1-600 seconds | No | The validity period of user authentication. The default value is **60**. |
  | SYNC_TYPE | Type: number Value range: see [SyncType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#synctype) | No | Type of sync supported by the asset. |
  | IS_PERSISTENT | Type: boolean | No | Whether to retain the asset when the application is uninstalled. The value **true** means to retain the asset even after the application is uninstalled. The value **false** means the opposite. |
  | DATA_LABEL_CRITICAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_LOCAL_112+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_212+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_312+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_412+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
  | REQUIRE_ATTR_ENCRYPTED14+ | Type: Boolean | No | Whether to query encrypted data of service-defined additional information. The value **true** means to query service-defined additional information stored in encrypted form; the value **false** means to query the service-defined additional information stored in unencrypted form. The default value is **false**. |
  | GROUP_ID18+ | Type: Uint8Array Length: 7-127 bytes | No | Group to which the asset to be queried belongs. By default, assets that do not belong to any group are queried. |
- **query()** parameters
  | Attribute Name (Tag) | Value | Mandatory | Description |
  | --- | --- | --- | --- |
  | ALIAS | Type: Uint8Array Length: 1-256 bytes | Yes | Asset alias, which uniquely identifies an asset. |
  | AUTH_CHALLENGE | Type: Uint8Array Length: 32 bytes | Yes | Challenge for the user authentication. |
  | AUTH_TOKEN | Type: Uint8Array Length: 1-1024 bytes since API version 20 Length: 148 bytes for API versions 11-19 | Yes | Authorization token obtained after the user authentication is successful. |
  | RETURN_TYPE | Type: number Value: asset.ReturnType.ALL | Yes | Type of the asset query result to return. |
  | ACCESSIBILITY | Type: number Value range: see [Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#accessibility) | No | Access control based on the lock screen status. |
  | REQUIRE_PASSWORD_SET | Type: boolean | No | Whether the asset is accessible only when a lock screen password is set. The value **true** means the asset is accessible only when a lock screen password is set. The value **false** means that the asset can be accessed regardless of whether a lock screen password is set. |
  | AUTH_TYPE | Type: number Value range: see [AuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#authtype) | No | Type of user authentication required for accessing the asset. |
  | SYNC_TYPE | Type: number Value range: see [SyncType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#synctype) | No | Type of sync supported by the asset. |
  | IS_PERSISTENT | Type: boolean | No | Whether to retain the asset when the application is uninstalled. The value **true** means to retain the asset even after the application is uninstalled. The value **false** means the opposite. |
  | DATA_LABEL_CRITICAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is service-defined and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_LOCAL_112+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_212+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_312+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_412+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | REQUIRE_ATTR_ENCRYPTED14+ | Type: Boolean | No | Whether to query the encrypted data of service customized supplementary information. The value **true** means to query the encrypted data of service customized supplementary information; the value **false** means to query the non-encrypted data of service customized supplementary information. The default value is **false**. |
  | GROUP_ID18+ | Type: Uint8Array Length: 7-127 bytes | No | Group to which the asset to be queried belongs. By default, assets that do not belong to any group are queried. |
- **postQuery()** parameters
  | Attribute Name (Tag) | Value | Mandatory | Description |
  | --- | --- | --- | --- |
  | AUTH_CHALLENGE | Type: Uint8Array Length: 32 bytes | Yes | Challenge for the user authentication. |
  | GROUP_ID18+ | Type: Uint8Array Length: 7-127 bytes | No | Group to which the asset to be cleared belongs. By default, the assets that do not belong to any group in the memory are cleared. |

#### Example

The **asset** module provides asynchronous and synchronous APIs. The following uses the asynchronous APIs as an example. For more information about the APIs, see [@ohos.security.asset (Asset Store Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset).

Before querying an asset, ensure that the asset that requires user authentication exists. For details about how to add an asset, see [Adding an Asset](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-add). Otherwise, the **NOT_FOUND** error (24000002) is reported.

Query asset **demo_alias** with user authentication. For details about **@ohos.userIAM.userAuth** used in the example, see [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#start10) in the userAuth documentation.

1. Include the header file and define the tool function.
  ```
  import { asset } from '@kit.AssetStoreKit';
  import { util } from '@kit.ArkTS';
  import { userAuth } from '@kit.UserAuthenticationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  function stringToArray(str: string): Uint8Array {
    let textEncoder = new util.TextEncoder();
    return textEncoder.encodeInto(str);
  }
  
  function arrayToString(arr: Uint8Array): string {
    let textDecoder = util.TextDecoder.create('utf-8', { ignoreBOM: true });
    let str = textDecoder.decodeToString(arr, { stream: false });
    return str;
  }
  ```
2. Develop the desired feature.
  ```
  async function userAuthenticate(challenge: Uint8Array): Promise<Uint8Array> {
    return new Promise((resolve, reject) => {
      const authParam: userAuth.AuthParam = {
        challenge: challenge,
        authType: [userAuth.UserAuthType.PIN],
        authTrustLevel: userAuth.AuthTrustLevel.ATL1,
      };
      const widgetParam: userAuth.WidgetParam = { title:' Enter the lock screen password. '};
      try {
        let userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
        userAuthInstance.on('result', {
          onResult(result) {
            if (result.result == userAuth.UserAuthResultCode.SUCCESS) {
              console.info(`User identity authentication succeeded.`);
              resolve(result.token);
            } else {
              console.error(`User identity authentication failed.`);
              reject();
            }
          }
        });
        userAuthInstance.start();
      } catch (error) {
        let err = error as BusinessError;
        console.error(`User identity authentication failed. Code is ${err.code}, message is ${err.message}`);
        reject();
      }
    })
  }
  
  function preQueryAsset(): Promise<Uint8Array> {
    return new Promise((resolve, reject) => {
      try {
        let query: asset.AssetMap = new Map();
        query.set(asset.Tag.ALIAS, stringToArray('user_auth_asset'));
        asset.preQuery(query).then((challenge: Uint8Array) => {
          resolve(challenge);
        }).catch(() => {
          reject();
        })
      } catch (error) {
        let err = error as BusinessError;
        console.error(`Failed to pre-query Asset. Code is ${err.code}, message is ${err.message}`);
        reject();
      }
    });
  }
  
  async function postQueryAsset(challenge: Uint8Array) {
    let handle: asset.AssetMap = new Map();
    handle.set(asset.Tag.AUTH_CHALLENGE, challenge);
    try {
      await asset.postQuery(handle);
      console.info(`Succeeded in post-querying Asset.`);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to post-query Asset. Code is ${err.code}, message is ${err.message}`);
    }
  }
  
  export async function queryUserAuthAsset(): Promise<string> {
    let result: string = '';
    // Step 1. Call asset.preQuery to obtain the challenge.
    await preQueryAsset().then(async (challenge: Uint8Array) => {
      try {
        // Step 2. Pass in the challenge to start the user authentication dialog box.
        let authToken: Uint8Array = await userAuthenticate(challenge);
        // Step 3. After the user authentication is successful, pass in the challenge and authorization token to query the plaintext of the asset.
        let query: asset.AssetMap = new Map();
        query.set(asset.Tag.ALIAS, stringToArray('user_auth_asset'));
        query.set(asset.Tag.RETURN_TYPE, asset.ReturnType.ALL);
        query.set(asset.Tag.AUTH_CHALLENGE, challenge);
        query.set(asset.Tag.AUTH_TOKEN, authToken);
        let res: asset.AssetMap[] = await asset.query(query);
        for (let i = 0; i < res.length; i++) {
          // Parse the secret.
          let secret: Uint8Array = res[i].get(asset.Tag.SECRET) as Uint8Array;
          // Convert Uint8Array into the string type.
          let secretStr: string = arrayToString(secret);
        }
        // Step 4. After the plaintext is obtained, call asset.postQuery to perform postprocessing.
        postQueryAsset(challenge);
        result = 'Succeeded in querying user-auth Asset';
      } catch (error) {
        // Step 5. If the operation after preQuery() fails, call asset.postQuery to perform postprocessing.
        postQueryAsset(challenge);
        result = 'Failed to query user-auth Asset';
      }
    }).catch((err: BusinessError) => {
      console.error(`Failed to pre-query Asset. Code is ${err.code}, message is ${err.message}`);
      result = 'Failed to query user-auth Asset';
    })
    return result;
  }
  ```
