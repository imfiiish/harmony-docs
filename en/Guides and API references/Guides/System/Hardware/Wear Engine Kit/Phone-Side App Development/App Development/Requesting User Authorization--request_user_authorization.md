---
title: "Requesting User Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request_user_authorization
fileName: request_user_authorization
lang: en
section: "Guides and API references > Guides > System > Hardware > Wear Engine Kit > Phone-Side App Development > App Development"
updated: "2026-12-02 11:53:27"
---
# Requesting User Authorization

To protect user privacy, the Wear Engine APIs need user authorization to work. It is recommended that you perform the operations in this section when users call Wear Engine's open capabilities for the first time.

#### Applying for Wearable Device Permissions

Your app can only access data upon user authorization on the HUAWEI ID sign-in screen and authorization screen. Users can select the data range to be authorized and grant only some data permissions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/F9mvr8g_TpSkKiSxsJJoXQ/en-us_image_0000002800109932.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4DF2F735C8BF982D622EC56CC1F93DE52E1B2CCEC5E9C30E2E3BFD18FA74D4B)

1. Call the [getAuthClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#wearenginegetauthclient) method in [wearEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api) to obtain the [AuthClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#authclient) object.
2. Define the authorization request class [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#authorizationrequest).
3. Call the [requestAuthorization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#requestauthorization) method to request authorization from users. An authorization screen will display for users to grant the permissions. (The sign-in screen will display first if a user has not signed in to their HUAWEI ID.) You can use the APIs properly only after obtaining the user authorization. Otherwise, error code **201** will be reported.
  - Ensure that the permissions requested have been approved after [applying for integrating Wear Engine](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_apply). Otherwise, error code **1008500004** will be reported.
  - This API can be called for multiple times. If the requested permissions have been granted, the authorization screen will no longer display and the API will return the granted permissions.
  - You can obtain the permissions requested by your app based on the [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#authorizationrequest) object in the input parameter. For details about the types of permissions required, please refer to [Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_apply).
  - The authorization result is returned through the [AuthorizationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#authorizationresponse) object.
  ```
  // Before using Wear Engine, import the wearEngine and related modules.
  import { wearEngine } from '@kit.WearEngine';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Step 1: Obtain the AuthClient object.
  let authClient: wearEngine.AuthClient = wearEngine.getAuthClient(this.getUIContext().getHostContext());
  
  // Step 2: Define the permission request class based on the permissions that require user authorization.
  let request: wearEngine.AuthorizationRequest = {
    permissions: [wearEngine.Permission.USER_STATUS]
  }
  
  // Step 3: Request user authorization.
  authClient.requestAuthorization(request).then(result => {
    console.info(`Succeeded in requesting authorize, authorized permissions is ${result.permissions}`);
  }).catch((error: BusinessError) => {
    console.error(`Failed to request authorize. Code is ${error.code}, message is ${error.message}`);
  })
  ```

#### Querying User Authorization Results

This API is used to query the app permissions granted by a user. If the required permissions are not granted, request authorization from the user by referring to [Applying for Wearable Device Permissions](#applying-for-wearable-device-permissions). You are advised to use this API to check whether the required permissions have been granted before requesting user authorization.

Ensure that the permissions have been approved after [applying for integrating Wear Engine](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_apply). Otherwise, error code **1008500004** will be reported.

1. Call the [getAuthClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#wearenginegetauthclient) method in [wearEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api) to obtain the [AuthClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#authclient) object.
2. Call the [getAuthorization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#getauthorization) method to query the granted permissions.
  ```
  // Before using Wear Engine, import the wearEngine and related modules.
  import { wearEngine } from '@kit.WearEngine';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Step 1: Obtain the AuthClient object.
  let authClient: wearEngine.AuthClient = wearEngine.getAuthClient(this.getUIContext().getHostContext());
  
  // Step 2: Call the API to query granted permissions.
  authClient.getAuthorization().then(result => {
    console.info(`Succeeded in getting authorized permissions, authorized permissions is ${result.permissions}`);
  }).catch((error: BusinessError) => {
    console.error(`Failed to get authorized permissions. Code is ${error.code}, message is ${error.message}`);
  })
  ```
