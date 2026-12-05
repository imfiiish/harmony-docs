---
title: "Obtaining a User's Risk Level Through Other Ways for HUAWEI ID Sign-in"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-on-demand-acquisition
fileName: account-get-risklevel-on-demand-acquisition
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID > Obtaining the Risk Level"
updated: "2026-12-02 11:49:33"
---
# Obtaining a User's Risk Level Through Other Ways for HUAWEI ID Sign-in

#### Use Cases

In scenarios where HUAWEI ID sign-in is used, the HUAWEI ID's risk level can be obtained during commercial marketing activities such as merchant subsidies and coupon distribution. This helps effectively identify bonus abuse risks, safeguard the proper use of marketing resources, reduce security-related losses for marketers, and ensure the smooth execution of promotional campaigns. The following describes how to use Account Kit to develop the capability of obtaining a user's risk level. If you need to obtain both the risk level and the mobile number, refer to [Mobile Number and Risk Level Retrieval Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-get-risklevel) for implementation.

#### Constraints

1. The scope for obtaining a user's risk level can only be used together with **openid**, **phone**, or **profile**. For details about all scopes supported by the API for obtaining a user's risk level, please refer to the [scope list](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest).
2. The capability of obtaining a user's risk level is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables was added in version 5.1.0(18), followed by support for TVs in version 5.1.1(19).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/0Ns5AJsGTg6gv3vGAzJ2Ow/en-us_image_0000002800110272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8708F5B57548834BA2EFA9388AC63AC3AE0719F6061132A62756FE99878184DE)

The process is as follows:

1. The app calls the authorization API by passing the necessary scope and permission. If the authorization is granted, the authorization code (temporary credential) will be returned. If the authorization is not granted, the flow will proceed as follows:
  1. If riskLevel is specified in scopes, the authorization API will directly return an authorization code.
  2. If riskLevel and profile/phone are specified in scopes, the authorization screen will be shown. After the user grants the authorization, the authorization API will return an authorization code.
2. The app sends the authorization code to its server. Then, the app server uses the client ID, client secret, and authorization code to obtain an access token from the Account Kit server, and uses the access token to request the user's risk level.

#### API Description

The table below lists the key APIs for obtaining the risk level of a user. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

| API | Description |
| --- | --- |
| [createAuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createauthorizationwithhuaweiidrequest)(): [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) | Obtains user authorization. Pass the **riskLevel** scope for obtaining the risk level and the **serviceauthcode** permission for obtaining an authorization code to [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest). Then, the authorization code can be obtained from the authorization result. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates an authorization request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the authorization request using a promise. You can parse [AuthorizationWithHuaweiIDCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidcredential) from the [AuthorizationWithHuaweiIDResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidresponse) subclass of [AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse). The [AuthorizationWithHuaweiIDCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidcredential) contains **authorizedScopes**, which can be used to check whether the risk level scope is successfully granted. For details about the parsing method, please refer to the sample code in [App-Side Development](#app-side-development). |

#### Prerequisites

1. Before coding, make sure that you have [configured the signing information and fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
2. Request the required scope before using the capability for obtaining a user's risk level.
  If the scope request is incomplete or rejected, error [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2) will be reported. Request the scope via [accountkit@huawei.com](mailto:accountkit@huawei.com).
  We will respond within 1–2 working days, so please check your email for updates. Provide necessary information based on the email template.
  **Subject**: Request the Scope for Obtaining the Risk Level
  **Body**: Describe the scope you want to request.
  **Company name**: xxx
  **App name**: xxx
  **App package name**: com.xxx.xxx
  **App ID**: 1xxxx12
  **Client ID**: 1xxxx14
  **Background**: Provide a brief introduction to your app.
  **Application scenario**: Describe the scenario by text, flowchart, or video. If needed, you can use the scenarios of similar apps for clearer description.
  **Necessity of the scope**: Please provide the necessity of the scope and information required by the app.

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
  // To obtain the risk level, set the scope as follows.
  authRequest.scopes = ['riskLevel'];
  // To obtain an authorization code, set the permission as follows:
  authRequest.permissions = ['serviceauthcode'];
  // Specify whether user authorization is required. If the value is true and the user has not signed in or granted authorization, the sign-in or authorization screen will be displayed.
  authRequest.forceAuthorization = true;
  // It is recommended to use generateRandomUUID to generate the state, which can be used for consistency checks to prevent cross-site attacks.
  authRequest.state = util.generateRandomUUID();
  ```
3. Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the authorization request, process the authorization result, and parse the authorization result to obtain the **authorizedScopes** and authorization code.
  ```
  // Execute the authorization request.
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
      let riskLevelAuthorized: boolean = false;
      const authorizationWithHuaweiIDCredential = authorizationWithHuaweiIDResponse?.data;
      const authorizedScopes = authorizationWithHuaweiIDCredential?.authorizedScopes;
      // Check whether the authorized scopes contain riskLevel.
      if (authorizedScopes?.includes('riskLevel')) {
          riskLevelAuthorized = true;
      }
      const authorizationCode = authorizationWithHuaweiIDCredential?.authorizationCode;
      // Process riskLevelAuthorized and authorizationCode.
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
    // When the app attempts to obtain the risk level and UI interaction is involved, you are advised to guide users using the corresponding error code prompts.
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

#### Server-Side Development

1. The app server calls the [API for obtaining user-level credentials](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token#prototype) with the client ID, client secret, and authorization code to request an access token and a refresh token from the Account Kit server.
2. The app server uses the access token to call the API for [obtaining a user's risk level](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel#prototype).
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your app does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, due to password change, HUAWEI ID sign-out, or device removal from the list of devices with the HUAWEI ID already signed in), the app can call the authorization API again for requesting user authorization to obtain an authorization code and use it to obtain an access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the app server needs to notify the app to call the authorization API again to request user authorization.
3. Based on the obtained user's risk level, the app server determines whether to perform additional verification on the user or block the user behavior.
