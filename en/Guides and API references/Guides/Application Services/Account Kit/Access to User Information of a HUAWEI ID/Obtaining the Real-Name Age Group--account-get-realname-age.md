---
title: "Obtaining the Real-Name Age Group"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-realname-age
fileName: account-get-realname-age
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID"
updated: "2026-12-02 11:49:17"
---
# Obtaining the Real-Name Age Group

#### Use Cases

When an app needs to obtain a user's real-name age group, it can use the age group authorization capability of Account Kit. After the user grants the authorization, the app can quickly obtain the user's real-name age group.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/JmGbHYc5QCeE7DYzRsF2TA/en-us_image_0000002828550167.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=10D037FAA0B2E098EE25D41788EDA2095D8B3C05CED36404C282164DC84AF3DD)

#### Constraints

The capability of obtaining a user's real-name age group is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables was introduced in version 5.1.0(18), and TV support followed in version 5.1.1(19).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/jsTPkxd_QPWlDwdTZ9NwWQ/en-us_image_0000002828670097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=748E883D11B9E591841C2B438B54393B71BE876A1EBE2695DFDAF4DEF1D1A484)

The process is as follows:

1. The app calls the authorization API by passing the necessary scope and permission. If user authorization is already obtained, an authorization code will be directly returned. If user authorization is not obtained, the authorization screen will be displayed. After user authorization, an authorization code will be returned.
2. The app sends the authorization code to its server. Then, the app server uses the client ID, client secret, and authorization code to obtain an access token from the Account Kit server, and uses the access token to obtain a user's real-name age group.

#### API Description

The table below lists the key APIs for obtaining a user's age group. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

| API | Description |
| --- | --- |
| [createAuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createauthorizationwithhuaweiidrequest)(): [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) | Obtains the authorization request object. Pass the **realNameAgeRange** scope for obtaining the user's real-name age group and the **serviceauthcode** permission for obtaining an authorization code to [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest). Then, the app will obtain an authorization code. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates an authorization request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the authorization request using a promise. |

The above APIs must be called within the lifecycle of a page or custom component.

#### Prerequisites

1. Before starting development, make sure that you have completed necessary preparations.

- Configure signing information and add a fingerprint. Otherwise, error [1001500001](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1) will be returned, indicating that the app's certificate fingerprint fails the verification.
- Apply for the scope for obtaining a user's age group. Otherwise, error [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2) will be returned, indicating that necessary scopes or permissions are not requested.

1. Make sure that a HUAWEI ID has signed in on the device. If not, show the sign-in screen.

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
  // To obtain the user's real-name age group, pass the scope as follows. Ensure that you have obtained the scope. Otherwise, error code 1001502014 will be returned.
  authRequest.scopes = ['realNameAgeRange'];
  // To obtain an authorization code, set the permission as follows.
  authRequest.permissions = ['serviceauthcode'];
  // Specify whether user authorization is required. If the value is true and the user has not signed in or granted authorization, the sign-in or authorization screen will be displayed.
  authRequest.forceAuthorization = true;
  // It is recommended to use generateRandomUUID to generate the state, which can be used for consistency checks to prevent cross-site attacks.
  authRequest.state = util.generateRandomUUID();
  ```
3. Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the authorization request, process the authorization result, parse the authorization code from the authorization result, and send the authorization code to the app server for processing.
  ```
  // Execute the request.
  try {
    // The following provides only code snippets. Use it in a custom component instance and pass a valid context object.
    const controller = new authentication.AuthenticationController(this.getUIContext().getHostContext());
    controller.executeRequest(authRequest).then((data) => {
      const authorizationWithHuaweiIDResponse = data as authentication.AuthorizationWithHuaweiIDResponse;
      const state = authorizationWithHuaweiIDResponse.state;
      // Normalize an empty state to an empty string.
      const normalizedRequestState = authRequest.state || '';
      const normalizedState = state || '';
      if (normalizedRequestState !== normalizedState) {
        hilog.error(0x0000, 'testTag', `Failed to authorize. The state is different, response state: ${state}`);
        return;
      }
      hilog.info(0x0000, 'testTag', 'Succeeded in authentication.');
      const authorizationWithHuaweiIDCredential = authorizationWithHuaweiIDResponse?.data;
      const authorizationCode = authorizationWithHuaweiIDCredential?.authorizationCode;
      // Logic for processing authorizationCode.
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
    // When the app attempts to obtain the real-name age group and UI interaction is involved, you are advised to guide users using the corresponding error code prompts.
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
      // Failed to obtain user information. Try another sign-in method.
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

#### Server-Side Development

1. The app server calls the [API for obtaining user-level credentials](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token#prototype) with the client ID, client secret, and authorization code to request an access token and a refresh token from the Account Kit server.
2. The app server uses the access token to call the [API for obtaining the real-name age group](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-realname-age-range-flag#prototype) to obtain the user's real-name age group.
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your app does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, due to password change, HUAWEI ID sign-out, or device removal from the list of devices with the HUAWEI ID already signed in), the app can call the authorization API again for requesting user authorization to obtain an authorization code and use it to obtain a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the app server needs to notify the app to call the authorization API again to request user authorization.
