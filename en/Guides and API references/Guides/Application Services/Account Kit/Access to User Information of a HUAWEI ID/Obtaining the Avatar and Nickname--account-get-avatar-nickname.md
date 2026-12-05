---
title: "Obtaining the Avatar and Nickname"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname
fileName: account-get-avatar-nickname
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID"
updated: "2026-12-02 11:48:39"
---
# Obtaining the Avatar and Nickname

#### Use Cases

Account Kit provides the service for an app to obtain a user's avatar and nickname. Once the user grants authorization for the app to access their avatar and nickname, their profile information can be quickly filled in. This section describes the capability of obtaining an avatar and nickname provided by Account Kit. Additionally, the [avatar selection button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-chooseavatar) provided by Scenario Fusion Kit can be used to obtain an avatar.

**Figure 1** Obtaining the avatar and nickname on a phone (subject to the actual display)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/SmQrx6QVSKKJ-SD47hdhrw/en-us_image_0000002828550161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B89335767F2DB83882F9E278BF9086D0C5796001EC5E93F4D81DE66691396F5A)

**Figure 2** Obtaining the avatar and nickname on a wearable (subject to the actual display)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/lK1KuE0yToWSPi9jTPTjkg/en-us_image_0000002828670091.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=952D18CBAAD9D9A95A59C7F6D3EAC45A9E8944F4738CD391724EE5631BCFDC4A)

#### Constraints

The capability of obtaining the avatar and nickname is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables was added in version 5.1.0(18), followed by support for TVs in version 5.1.1(19).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/ZJ-k_EwcTjysqM46evYcPw/en-us_image_0000002800270200.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B05106F55B634773596FEC487349BF0CC3A4143F130A67C4D7126A34525D3AD)

The process is as follows:

1. The app calls the authorization API, to which requested scopes are passed, to try obtaining a user's avatar and nickname.
2. If the user has authorized the app, the user's avatar and nickname can be retrieved.
3. If the user has not authorized the app, the authorization screen will be displayed. After the user grants authorization, the user's avatar and nickname can be retrieved.
4. The app can download the avatar from the URL in the returned information.

#### API Description

The table below lists the key APIs for obtaining the avatar and nickname of a user. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

| API | Description |
| --- | --- |
| [createAuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createauthorizationwithhuaweiidrequest)(): [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) | Obtains the authorization request object. Pass the **profile** scope for obtaining the avatar and nickname and the **serviceauthcode** permission for obtaining an authorization code to the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) object. Then, the avatar and nickname, as well as the authorization code can be obtained from the authorization result. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates an authorization request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the authorization request using a promise. The avatar and nickname can be parsed from the [AuthorizationWithHuaweiIDResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidresponse) subclass of [AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse). For details about the parsing method, please refer to the sample code in [App-Side Development](#app-side-development). |

1. The above APIs must be called within the lifecycle of a page or custom component.
2. If no nickname is set, the mobile number or email address bound to the HUAWEI ID will be returned anonymously by default.
3. After a user updates the avatar, the original avatar URL becomes invalid immediately. To ensure that the avatar can be properly displayed, it is advised to download and save the avatar before using it. This prevents service processes from being affected due to invalid avatar links.

#### Prerequisites

Before coding, make sure that you have [configured the signing information and fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id). No additional scope or permission needs to be requested for the scenario described in this topic.

Error [1001500001 App Certificate Fingerprint Verification Failure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1) will be returned if the public key fingerprint is not configured correctly.

#### Development Procedure

#### App-Side Development

1. Import the [authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication) module and related common modules.
  ```
  import { authentication } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { util } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Create an authorization request and set parameters.
  ```
  // Create an authorization request and set parameters.
  const authRequest = new authentication.HuaweiIDProvider().createAuthorizationWithHuaweiIDRequest();
  // To obtain the avatar and nickname, pass the following scope:
  authRequest.scopes = ['profile'];
  // If you need to perform server-side development to obtain the user's avatar and nickname, pass the following permission to obtain **authorizationCode**:
  authRequest.permissions = ['serviceauthcode'];
  // Specify whether user authorization is required. If the value is true and the user has not signed in or granted authorization, the sign-in or authorization screen will be displayed.
  authRequest.forceAuthorization = true;
  // It is recommended to use generateRandomUUID to generate the state, which can be used for consistency checks to prevent cross-site attacks.
  authRequest.state = util.generateRandomUUID();
  ```
3. Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the authorization request, process the authorization result, and parse the authorization result to obtain the avatar, nickname, and authorization code.
  ```
  // Execute the authorization request.
  try {
    // The following provides only code snippets. Use it in a custom component instance and pass a valid context object.
    const controller = new authentication.AuthenticationController(this.getUIContext().getHostContext());
    controller.executeRequest(authRequest).then((data) => {
      const authorizationWithHuaweiIDResponse = data as authentication.AuthorizationWithHuaweiIDResponse;
      const state = authorizationWithHuaweiIDResponse?.state;
      // Normalize an empty state to an empty string.
      const normalizedRequestState = authRequest.state || '';
      const normalizedState = state || '';
      if (normalizedRequestState !== normalizedState) {
        hilog.error(0x0000, 'testTag', `Failed to authorize. The state is different, response state: ${state}`);
        return;
      }
      hilog.info(0x0000, 'testTag', 'Succeeded in authentication.');
      const authorizationWithHuaweiIDCredential = authorizationWithHuaweiIDResponse?.data;
      const avatarUri = authorizationWithHuaweiIDCredential?.avatarUri;
      const nickName = authorizationWithHuaweiIDCredential?.nickName;
      // Process avatarUri and nickName.
      const authorizationCode = authorizationWithHuaweiIDCredential?.authorizationCode;
      // In the server-side development scenario that involves the retrieval of user avatars and nicknames, you need to process the authorization code.
      // ...
    }).catch((err: BusinessError) => {
      // ...
      dealAllError(err);
    });
  } catch (error) {
    dealAllError(error);
  }
  ```
  ```
  // Handle the error.
  function dealAllError(error: BusinessError): void {
    hilog.error(0x0000, 'testTag', `Failed to obtain userInfo. Code: ${error.code}, message: ${error.message}`);
    // When the app attempts to obtain a user's avatar and nickname and UI interaction is involved, you are advised to guide users using the corresponding error code prompts.
    if (error.code === ErrorCode.ERROR_CODE_LOGIN_OUT) {
      // Not signed in with a HUAWEI ID. Sign in with a HUAWEI ID and try again.
    } else if (error.code === ErrorCode.ERROR_CODE_NETWORK_ERROR) {
      // Network error. Check the network connection and try again.
    } else if (error.code === ErrorCode.ERROR_CODE_USER_CANCEL) {
      // Authorization canceled by the user.
    } else if (error.code === ErrorCode.ERROR_CODE_SYSTEM_SERVICE) {
      // System service exception. Try again later.
    } else if (error.code === ErrorCode.ERROR_CODE_REQUEST_REFUSE) {
      // Repeated request. No further action is needed.
    } else {
      // Failed to obtain user information. Try again later.
    }
  }
  
  export enum ErrorCode {
    // No HUAWEI ID has been signed in.
    ERROR_CODE_LOGIN_OUT = 1001502001,
    // Network error.
    ERROR_CODE_NETWORK_ERROR = 1001502005,
    // Authorization canceled by the user.
    ERROR_CODE_USER_CANCEL = 1001502012,
    // System service exception.
    ERROR_CODE_SYSTEM_SERVICE = 12300001,
    // Repeated request.
    ERROR_CODE_REQUEST_REFUSE = 1001500002
  }
  ```

#### (Optional) Server-Side Development

You can determine whether to make server-side development according to your service requirements.

1. The app server calls the [API for obtaining user-level credentials](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token#prototype) with the client ID, client secret, and authorization code to request an access token and a refresh token from the Account Kit server.
2. The app server calls the [API for obtaining user information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#prototype) with the access token, and retrieves the user's avatar and nickname from the obtained user information.
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your app does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, due to password change, HUAWEI ID sign-out, or device removal from the list of devices with the HUAWEI ID already signed in), the app can call the authorization API again for requesting user authorization to obtain an authorization code and use it to obtain an access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the app server needs to notify the app to call the authorization API again to request user authorization.
