---
title: "Signing In with a Custom Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-unionid-login-api
fileName: account-unionid-login-api
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Sign-In > Signing In with HUAWEI ID (Obtaining the UnionID and OpenID)"
updated: "2026-12-02 11:49:28"
---
# Signing In with a Custom Button

#### Use Cases

You can provide a custom HUAWEI ID sign-in button on the sign-in screen of your app according to the [rules specified](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344#section2624430102713). When a user taps the button, your app calls the HUAWEI ID sign-in API to obtain an authorization code and exchanges it with your app server to obtain the user's UnionID and OpenID to complete sign-in.

#### Constraints

The capability of signing in with a custom button is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables was introduced in version 5.1.0(18), and TV support followed in version 5.1.1(19).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/BH8YdpaCRFGOoD0jmU_vEA/en-us_image_0000002828670087.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=45A9995DE3B095F3FB9E0D2BE2FA1027161AF0FD4D59EC164D9547A27624E483)

The process is as follows:

1. Display the custom button and call the sign-in API (steps 1 to 4).
  1. The user opens the app and taps the custom sign-in button. The app calls the HUAWEI ID sign-in API with parameters such as forceLogin to request HUAWEI ID information after user consent.
  2. If no HUAWEI ID has signed in, the app shows the screen for HUAWEI ID sign-in. After the user has signed in using a HUAWEI ID, information like an authorization code is returned to the app.
  3. If the HUAWEI ID has signed in, information like the authorization code is directly returned to the app.
2. Associate the user with an in-app account (steps 5 to 14).
  1. The app server uses the authorization code to obtain an access token, and then calls the API for parsing credentials with the access token to obtain user information. Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks.
  2. The app server sends the sign-in credential (SessionId) and UnionID/OpenID to the app. The app then checks whether the user has signed in with a HUAWEI ID based on the UnionID/OpenID.
  3. After verifying the user ID (UnionID/OpenID) and the sign-in credential (SessionId), the app checks whether the user has been associated with the app's system database based on the UnionID/OpenID. If so, the sign-in process is complete. If not, create a new in-app account and bind the UnionID/OpenID to the in-app account.

#### API Description

The table below lists the key APIs involved in the process of obtaining the UnionID for sign-in. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

| API | Description |
| --- | --- |
| [createLoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createloginwithhuaweiidrequest)(): [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) | Creates a HUAWEI ID sign-in request. The **forceLogin** parameter in [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) specifies whether to forcibly show the HUAWEI ID sign-in screen when a user does not have their HUAWEI ID signed in on the device. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates a sign-in request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the sign-in request using a promise. |

The above APIs must be called within the lifecycle of a page or custom component.

#### Prerequisites

Before coding, make sure that you have [configured the signing information and fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id). No additional scope or permission needs to be requested for the scenario described in this topic.

#### App-Side Development

1. Customize the HUAWEI ID sign-in button based on [the rules specified here](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344#section2624430102713). Do as follows to implement the ability to call the HUAWEI ID sign-in API for a tap event.
2. Import the [authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication) module and related common modules.
  ```
  import { authentication } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { util } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
3. Create a sign-in request and set parameters.
  ```
  // Create a sign-in request and set parameters.
  const loginRequest = new authentication.HuaweiIDProvider().createLoginWithHuaweiIDRequest();
  // Specify whether user authorization is required. If the value is true and the user has not signed in or granted authorization, the sign-in or authorization screen will be displayed.
  loginRequest.forceLogin = true;
  // It is recommended to use generateRandomUUID to generate the state, which can be used for consistency checks to prevent cross-site attacks.
  loginRequest.state = util.generateRandomUUID();
  ```
4. Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the sign-in request, and process the sign-in result to obtain the authorization code and ID token. Then, send the authorization code to the app server. For details, please refer to steps **a** and **b** in [Development for App-App Server Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#development-for-app-app-server-interaction). Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks. The app can obtain the public key provided by the Account Kit server from the public address and verify the signature and necessary information in the ID token to prove that they are not tampered with. For details about how to parse the ID token, please refer to [Parsing and Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-12#parsing-and-verification).
  ```
  // Execute the sign-in request.
  try {
    // The following provides only code snippets. Use it in a custom component instance and pass a valid context object.
    const controller = new authentication.AuthenticationController(this.getUIContext().getHostContext());
    controller.executeRequest(loginRequest).then((response: authentication.LoginWithHuaweiIDResponse) => {
      const loginWithHuaweiIDResponse = response as authentication.LoginWithHuaweiIDResponse;
      const state = loginWithHuaweiIDResponse.state;
      // Normalize an empty state to an empty string.
      const normalizedRequestState = loginRequest.state || '';
      const normalizedState = state || '';
      if (normalizedRequestState !== normalizedState) {
        hilog.error(0x0000, 'testTag', `Failed to login. The state is different, response state: ${state}`);
        return;
      }
      hilog.info(0x0000, 'testTag', 'Succeeded in logging in.');
      const loginWithHuaweiIDCredential = loginWithHuaweiIDResponse?.data;
      const authorizationCode = loginWithHuaweiIDCredential?.authorizationCode;
      // Logic for processing authorizationCode.
    }).catch((error: BusinessError) => {
      dealAllError(error);
    });
  } catch (error) {
    dealAllError(error);
  }
  ```
  ```
  // Handle the error.
  function dealAllError(error: BusinessError): void {
    hilog.error(0x0000, 'testTag', `Failed to login. Code: ${error.code}, message: ${error.message}`);
    // In sign-in scenarios involving UI interactions, it is advised to guide users with the following error code prompts:
    if (error.code === ErrorCode.ERROR_CODE_LOGIN_OUT) {
      // HUAWEI ID not signed in. Use a HUAWEI ID to sign in and try again, or sign in to the app in another way.
    } else if (error.code === ErrorCode.ERROR_CODE_NETWORK_ERROR) {
      // Network error. Check the network connection and try again.
    } else if (error.code === ErrorCode.ERROR_CODE_INTERNAL_ERROR) {
      // Failed to sign in. Try another way.
    } else if (error.code === ErrorCode.ERROR_CODE_USER_CANCEL) {
      // Authorization canceled by the user.
    } else if (error.code === ErrorCode.ERROR_CODE_SYSTEM_SERVICE) {
      // System service exception. Try again later or sign in to the app in another way.
    } else if (error.code === ErrorCode.ERROR_CODE_REQUEST_REFUSE) {
      // Repeated request. No further action is needed.
    } else {
      // Failed to sign in. Try another way.
    }
  }
  
  export enum ErrorCode {
    // No HUAWEI ID has been signed in.
    ERROR_CODE_LOGIN_OUT = 1001502001,
    // Network error.
    ERROR_CODE_NETWORK_ERROR = 1001502005,
    // Internal error.
    ERROR_CODE_INTERNAL_ERROR = 1001502009,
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
2. Use the access token to call the [API for parsing credentials](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-token-info#prototype) to obtain the UnionID of a user.
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-token-info#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your app does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, due to password change, HUAWEI ID sign-out, or device removal from the list of devices with the HUAWEI ID already signed in), the app can call the authorization API again for requesting user authorization to obtain an authorization code and use it to obtain a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the app server needs to notify the app to call the authorization API again to request user authorization.
3. The app checks whether the user has been bound to its own account system based on the obtained UnionID. If so, user sign-in is complete; if not, create a new app account, bind the UnionID to the app account, and then complete user sign-in.
