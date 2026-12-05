---
title: "Sign-In"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-silent-login
fileName: account-atomic-silent-login
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account"
updated: "2026-11-19 02:50:21"
---
# Sign-In

#### Use Cases

By integrating the HUAWEI ID sign-in capability built based on [OAuth 2.0](https://oauth.net/2/) and [OpenID Connect](https://openid.net/connect/), an atomic service can easily obtain the identity information of HUAWEI ID users to quickly establish its own user system.

When a user starts an atomic service, the service obtains the user's identity information (namely UnionID and OpenID) and signs the user in silently, without asking the user to sign in or sign up by tapping the relevant button. You can refer to the [sample code](https://gitcode.com/HarmonyOS_Samples/account-kit-samplecode-clientdemo-for-atomicservice-arkts) of Account Kit to implement the silent sign-in capability.

If you want to synchronize historical data assets for a user when linking the user with a registered account, you can apply for [obtaining the mobile number](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber) from the user.

#### Constraints

The sign-in capability is supported on phones, tablets, and PCs/2-in-1 devices. Starting from version 5.1.1(19), it is also supported on TVs.

#### Basic Concepts

HUAWEI ID user identifiers include UnionID and OpenID. For details about the formats of the identifiers, please refer to [Formats of OpenID and UnionID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-faq#formats-of-openid-and-unionid). The table below lists their definitions and use cases. The table below lists their definitions and use cases.

| Item | UnionID | OpenID |
| --- | --- | --- |
| Definition | UnionID is the unique identifier of a HUAWEI ID user under the same developer account. If a developer has multiple atomic services, all atomic services under the same developer account will obtain the same UnionID for a specific user. | OpenID is a unique identifier for a HUAWEI ID user within an atomic service. Different atomic services, regardless of whether they belong to the same developer account, will obtain different OpenIDs for the same user. |
| Application scenario | To uniquely identify a user under the same developer account, **UnionID is recommended.** | To uniquely identify a user within the same atomic service, you can use OpenID. |

When developing atomic services, you need to consider whether the data of the same user can be exchanged between atomic services and non-atomic services. If you once used OpenID to associate user data within non-atomic services, it is recommended that you change to use UnionID to ensure that your users can inherit their data from earlier versions after using atomic services. For details about the switchover, please refer to [Obtaining the UnionID Through the OpenID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-unionid).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/cWJP0vF9TryTcZ09yYgHXw/en-us_image_0000002787187404.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=D64EA32E5C62934D08D5D3A8FF155997A061B6653EEE966DB76A5BFCB04F4EA5)

Process description:

1. Call the sign-in API (steps 1 to 3):
  1. The user launches the atomic service. The atomic service calls the sign-in API with forceLogin set to false.
  2. If the HUAWEI ID has signed in and the API is successfully called, the atomic service will obtain the sign-in result including an authorization code. Please note that if the HUAWEI ID has not signed in, error 1001502001 will be returned. Handle it as needed.
2. Associate the user with an atomic service account (steps 4 to 13):
  1. The atomic service server uses the authorization code to obtain an access token, and then calls the API for obtaining user information with the access token to obtain user information. Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks.
  2. The atomic service server sends the sign-in credential (SessionId) and UnionID/OpenID to the atomic service. The atomic service then checks whether the user has signed in with a HUAWEI ID based on the UnionID/OpenID.
  3. The atomic service verifies the UnionID/OpenID and the sign-in credential (SessionId) to ensure security, and completes silent sign-in.

#### API Description

The table below lists the key APIs for silent sign-in. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

| API | Description |
| --- | --- |
| [createLoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createloginwithhuaweiidrequest)(): [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) | Creates a HUAWEI ID sign-in request. The **forceLogin** parameter in [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) specifies whether to forcibly show the HUAWEI ID sign-in screen when a user does not have their HUAWEI ID signed in on the device. In the silent sign-in scenario, set this parameter to **false**. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates a sign-in request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the sign-in request using a promise. |

#### Prerequisites

Before coding, make sure that you have [configured signing information and added a fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id). No scopes need to be requested for this scenario.

#### Atomic Service–Side Development

1. Import the [authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication) module and related common modules.
  ```
  import { authentication } from '@kit.AccountKit';
  import { util } from '@kit.ArkTS';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Create a sign-in request and set parameters.
  ```
  // Create a sign-in request and set parameters.
  const loginRequest = new authentication.HuaweiIDProvider().createLoginWithHuaweiIDRequest();
  // false: If the user has not signed in with the HUAWEI ID, the HUAWEI ID sign-in screen will not be displayed, and error code 1001502001 will be returned.
  loginRequest.forceLogin = false;
  // You are advised to use generateRandomUUID to generate the state, which can be used for consistency comparison to prevent cross-site attacks.
  loginRequest.state = util.generateRandomUUID();
  ```
3. Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the sign-in request, and process the sign-in result to obtain the authorization code and ID token. Then, send the authorization code to the atomic service server. For details, please refer to steps **a** and **b** in [Development for App-App Server Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#development-for-app-app-server-interaction). Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks. The atomic service can obtain the public key provided by the Account Kit server from the public website and verify the signature and necessary information in the ID token to prove that they are not tampered with. For details about how to parse the ID token, please refer to [Parsing and Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-12#parsing-and-verification).
  ```
  // Execute the sign-in request.
  try {
    const controller = new authentication.AuthenticationController();
    controller.executeRequest(loginRequest).then((response: authentication.LoginWithHuaweiIDResponse) => {
        const loginWithHuaweiIDResponse = response as authentication.LoginWithHuaweiIDResponse;
        const state = loginWithHuaweiIDResponse.state;
        // If state is empty, normalize it to an empty string.
        const normalizedRequestState = loginRequest.state || '';
        const normalizedState = state || '';
        if (normalizedRequestState !== normalizedState) {
          hilog.error(0x0000, 'testTag', `Failed to login. The state is different, response state: ${state}`);
          return;
        }
        hilog.info(0x0000, 'testTag', 'Succeeded in logging in.');
        const loginWithHuaweiIDCredential = loginWithHuaweiIDResponse?.data;
        const authorizationCode = loginWithHuaweiIDCredential?.authorizationCode;
        const idToken = loginWithHuaweiIDCredential?.idToken;
        // Process the authorization code and ID token.
    }).catch((error: BusinessError) => {
      dealAllError(error);
    })
  } catch (error) {
    dealAllError(error);
  }
  ```
  ```
  // Handle the error.
  function dealAllError(error: BusinessError): void {
    hilog.error(0x0000, 'testTag', 'Failed to login, errorCode=%{public}d, errorMsg=%{public}s', error.code,
      error.message);
    // In sign-in scenarios involving UI interactions, it is advised to guide the user with the following error code prompts:
    if (error.code === ErrorCode.ERROR_CODE_LOGIN_OUT) {
      // HUAWEI ID not signed in. Use a HUAWEI ID to sign in and try again, or sign in using another method.
    } else if (error.code === ErrorCode.ERROR_CODE_NETWORK_ERROR) {
      // Network error. Check the network connection and try again.
    } else if (error.code === ErrorCode.ERROR_CODE_INTERNAL_ERROR) {
      // Failed to sign in. Try another way.
    } else if (error.code === ErrorCode.ERROR_CODE_USER_CANCEL) {
      // Authorization canceled by the user.
    } else if (error.code === ErrorCode.ERROR_CODE_SYSTEM_SERVICE) {
      // System service exception. Try again later or sign in using another method.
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

#### Server Development

1. The atomic service server uses the client ID, client secret, and authorization code to call the [API for obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token#prototype) to request an access token and a refresh token from the Account Kit server.
2. Use the access token to call the API for [Prototype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-token-info#prototype) to obtain the UnionID of a user.
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-token-info#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your atomic service does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, the password is changed, the HUAWEI ID is signed out, or a device is removed from the list of devices already signed in with the HUAWEI ID), the atomic service can call the authorization API again to request user authorization for obtaining an authorization code, and use it to get a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the atomic service server needs to notify the atomic service to call the authorization API again to request user authorization.
3. The atomic service checks whether the user has been bound to its own account system based on the obtained UnionID. If so, user sign-in is complete; if not, create a new atomic service account, bind the UnionID to the atomic service account, and then complete user sign-in.
