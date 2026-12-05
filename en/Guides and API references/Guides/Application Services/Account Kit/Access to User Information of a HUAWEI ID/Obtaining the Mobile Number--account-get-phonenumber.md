---
title: "Obtaining the Mobile Number"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber
fileName: account-get-phonenumber
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID"
updated: "2026-12-02 11:48:49"
---
# Obtaining the Mobile Number

#### Use Cases

When your app needs to obtain a user's mobile number, it can use the mobile number authorization capability provided by Account Kit to send a mobile number authorization request to the user. After the user agrees to the authorization, your app can obtain the user's mobile number and proceed to provide services. The following describes the mobile number authorization capability provided by Account Kit. You can also use the [Mobile Number Quick Verification Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-getphonenumber) to implement the capability of obtaining a user's mobile number.

1. The mobile number that a user associates with their HUAWEI ID or newly adds will be verified. **The verification is not necessarily in real time and requires user authorization only for the first time.**
2. If a user has signed in with an in-app account and the account has been bound to the UnionID of the user's HUAWEI ID, the app, when obtaining user information such as the mobile number, can determine whether to check the consistency between the UnionID bound to the in-app account and that of the HUAWEI ID.

**Figure 1** Obtaining the mobile number on a phone (for reference only)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/3Ww37rftRfKN-L77Mb-mDg/en-us_image_0000002800110268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=05387127901D699D467AF95F1682771BE695F3F5B6570BBD7862A2AE8020D507)

**Figure 2** Obtaining the mobile number on a wearable (for reference only)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/OlO_Nqx0SVqh9Ttj4Xb9Aw/en-us_image_0000002828550163.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4351375D5F68AA36250E235DF2442E1147E85465CFE15BAAB8B27C4BEA8E76C2)

#### Constraints

1. Ensure that your app meets the mobile number usage requirement in the [Regulations on the Scope of Necessary Personal Information for Common Types of Mobile Internet Applications](https://appinchina.co/government-documents/notice-on-issuing-the-regulations-on-the-scope-of-necessary-personal-information-for-common-types-of-mobile-internet-applications/). (Huawei does not assume any responsibility for the content on third-party websites.)
2. This capability cannot be used to obtain the mobile number of a child account.
3. The capability of obtaining the mobile number is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables was introduced in version 5.1.0(18), and TV support followed in version 5.1.1(19).
4. Currently, the capability of obtaining the mobile number can be used only by game apps.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/JajlFXfxRGuCwmkOtb7vXg/en-us_image_0000002828670093.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E68DAF51C86F0740093D223A528417169603235FD3D98F2DCCD4E36F6BD1163)

The process is as follows:

1. The app calls the authorization API by passing the necessary scope and permission. If user authorization is already obtained, an authorization code will be directly returned. If user authorization is not obtained, the authorization screen will be displayed. After user authorization, an authorization code will be returned.
2. The app sends the authorization code to its server. Then, the app server uses the client ID, client secret, and authorization code to obtain an access token from the Account Kit server, and uses the access token to request user information.
3. The app obtains the mobile number, UnionID, and OpenID from the user information.

#### API Description

The table below lists the key APIs for obtaining a mobile number. For details about the APIs, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

| API | Description |
| --- | --- |
| [createAuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createauthorizationwithhuaweiidrequest)(): [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) | Obtains user authorization. Pass the **phone** scope for obtaining the mobile number and the **serviceauthcode** permission for obtaining an authorization code to [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest). Then, the app will obtain an authorization code. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates an authorization request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the authorization request using a promise. |

The above APIs must be called within the lifecycle of a page or custom component.

#### Prerequisites

1. Make [necessary preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions).
  - Configure signing information and add a fingerprint. Otherwise, error [1001500001](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1) will be returned, indicating that the app's certificate fingerprint fails the verification.
  - Apply for the scope for obtaining a user's mobile number. Otherwise, error [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2) will be returned, indicating that necessary scopes or permissions are not requested.
2. Make sure that a HUAWEI ID has signed in. If not, show the sign-in screen.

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
  // To obtain the user's mobile number, pass the scope as follows. Ensure that you have obtained the scope. Otherwise, error code 1001502014 will be returned.
  authRequest.scopes = ['phone'];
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
    // When the app attempts to obtain the mobile number and UI interaction is required, you are advised to guide users using the corresponding error code prompts.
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
2. The app server uses the access token to call the [API for obtaining user information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-phone#prototype), and retrieves the user's mobile number, UnionID, and OpenID from the obtained user information.
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your app does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, due to password change, HUAWEI ID sign-out, or device removal from the list of devices with the HUAWEI ID already signed in), the app can call the authorization API again for requesting user authorization to obtain an authorization code and use it to obtain a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the app server needs to notify the app to call the authorization API again to request user authorization.
