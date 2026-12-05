---
title: "Obtaining the Avatar and Nickname Through the Relevant API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-avatar-nickname-api
fileName: account-guide-atomic-get-avatar-nickname-api
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Access to User Information of a HUAWEI ID > Obtaining the Avatar and Nickname"
updated: "2026-11-19 02:50:33"
---
# Obtaining the Avatar and Nickname Through the Relevant API

#### Use Cases

Account Kit provides the service for an atomic service to obtain a user's avatar and nickname. Once the user grants authorization for the atomic service to access their avatar and nickname, their profile information can be quickly filled in. This section describes the capability of obtaining an avatar and nickname provided by Account Kit.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/LI9EwEvyReWi633CFRwjxQ/en-us_image_0000002787027458.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=06AEA71D781FA7C6691FDA0423593F001FDACF03B0FC605123B0CC09E3A67C8E)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/DAwT9KffT9KxZPDj5ieGlw/en-us_image_0000002816266853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD482856F9FB4C48812B4F0245B0C060EBB701A60091E528609E7C17ACF090B6)

Process description:

1. The atomic service calls the authorization API with the **profile** scope to obtain the avatar and nickname.
2. If the user has granted authorization to the atomic service, the avatar and nickname can be directly obtained.
3. If the user has not authorized the atomic service, the authorization screen will be displayed. After the user grants authorization, the user's avatar and nickname can be retrieved.
4. After obtaining the avatar information, you can download the avatar from the URL and use the avatar.

#### API Description

The following table lists the key APIs involved in the process of obtaining the avatar and nickname.

| API | Description |
| --- | --- |
| [createAuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createauthorizationwithhuaweiidrequest)(): [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) | Obtains user authorization. Pass the **profile** scope for obtaining the avatar and nickname and the **serviceauthcode** permission for obtaining the authorization code to [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest), and then pass the **supportAtomicService** parameter and set it to **true**. In this way, the avatar, nickname, and authorization code can be obtained from the authorization result. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates an authorization request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the authorization request using a promise. The avatar and nickname can be parsed from the [AuthorizationWithHuaweiIDResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidresponse) subclass of [AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse). For details about the parsing method, please refer to the sample code in [Atomic Service–Side Development](#atomic-serviceside-development). |

1. The above APIs must be called within the lifecycle of a page or custom component.
2. If no nickname is set, the mobile number or email address bound to the HUAWEI ID will be returned anonymously by default.
3. After a user updates the avatar, the original avatar link becomes invalid immediately. To ensure that the avatar can be properly displayed, it is advised to download and save the avatar before using it. This prevents service processes from being affected due to invalid avatar links.

#### Prerequisites

Before coding, make sure that you have [configured signing information and added a fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id). No scopes need to be requested for this scenario.

If the public key fingerprint is incorrectly configured, error [1001500001 Fingerprint Certificate Verification Failure](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-faq#section1001500001-fingerprint-certificate-verification-failure) will be returned.

#### Development Procedure

#### Atomic Service–Side Development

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
  // The supportAtomicService parameter must be passed and set to true.
  authRequest.supportAtomicService = true;
  // For server-side development, pass the following permission to obtain authorizationCode:
  authRequest.permissions = ['serviceauthcode'];
  // Specify whether user authorization is required. If the value is true and the user has not signed in or granted authorization, the sign-in or authorization screen will be displayed.
  authRequest.forceAuthorization = true;
  // You are advised to use generateRandomUUID to generate the state, which can be used for consistency comparison to prevent cross-site attacks.
  authRequest.state = util.generateRandomUUID();
  ```
3. Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the authorization request, process the authorization result, and parse the authorization result to obtain the avatar, nickname, and authorization code.
  ```
  // Execute the authorization request.
  try {
    // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
    const controller = new authentication.AuthenticationController(this.getUIContext().getHostContext());
    controller.executeRequest(authRequest).then((data) => {
      const authorizationWithHuaweiIDResponse = data as authentication.AuthorizationWithHuaweiIDResponse;
      const state = authorizationWithHuaweiIDResponse.state;
      // If state is empty, normalize it to an empty string.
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
    }).catch((err: BusinessError) => {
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
    // When the atomic service attempts to obtain user avatars and nicknames and UI interaction is involved, you are advised to guide users using the corresponding error code prompts.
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
      // Other errors. Try again later.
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

You can choose whether to implement server-side development based on your service needs. Avatar and nickname data returned by the app may be delayed in synchronization. If up-to-date avatar and nickname data is required, obtaining the data through the server is recommended.

1. The atomic service server uses the client ID, client secret, and authorization code to call the [API for obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token#prototype) to request an access token and a refresh token from the Account Kit server.
2. The atomic service server calls the [API for obtaining user information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#prototype) with the access token to obtain the user information, and retrieves the user's avatar and nickname from the obtained user information.
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your atomic service does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, the password is changed, the HUAWEI ID is signed out, or a device is removed from the list of devices already signed in with the HUAWEI ID), the atomic service can call the authorization API again to request user authorization for obtaining an authorization code, and use it to get a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the atomic service server needs to notify the atomic service to call the authorization API again to request user authorization.
