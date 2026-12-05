---
title: "Obtaining the Risk Level"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-risklevel
fileName: account-guide-atomic-get-risklevel
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Access to User Information of a HUAWEI ID"
updated: "2026-11-19 02:50:31"
---
# Obtaining the Risk Level

#### Use Cases

When an atomic service needs to obtain a user's risk level, it can use the user risk level retrieval capability provided by Account Kit to implement the following:

1. Atomic service sign-in risk control: When the atomic service is signed in using a HUAWEI ID, the risk level of the HUAWEI ID can be obtained, enabling protection against high-risk accounts and enhancing the atomic service security.
2. Marketing fraud prevention: During atomic service marketing campaigns (for example, merchant's subsidies and coupon distribution), HUAWEI ID risk levels can be obtained to detect potential fraud. This safeguards marketing resources from abuse, minimizes financial losses due to security breaches, and ensures campaign effectiveness.

Account Kit identifies account risk levels as follows:

| Risk Level | Description | Handling Suggestion |
| --- | --- | --- |
| 0 | No obvious risks detected. For example, a user registers an account through legitimate means and uses a Huawei phone normally, without engaging in irregular activities such as batch operations, automation tools, or account farming. | Lift restrictions upon confirmation of no risks. |
| 1 | Low risk. Risk factors are identified, and the overall assessment indicates a low level of risk. | Implement simple verification through methods such as verification code and SMS or manual review. |
| 2 | Medium risk. Risk factors are identified, and the overall assessment indicates a medium level of risk. | Implement measures to avoid damage based on the service scenario. For example, reduce the likelihood of granting high-level rewards in marketing campaigns, downweight votes in ranking campaigns, and require secondary verification for registration and sign-in. |
| 3 | High risk. Risk factors are identified, and the overall assessment indicates a high level of risk. | Intercept the behavior. For example, award no prize or only the minimum red envelope in red envelope campaigns, exclude votes in ranking campaigns, require secondary verification for registration and sign-in, or restrict the current high-risk operation. |
| 4 | Unknown. The risk level is undetermined. | Make the final decision by taking into account the account's historical behavior and the service context. |

#### Constraints

The scope for obtaining a user's risk level can only be used together with **openid** or **profile**. If you need to obtain the mobile number and the risk level at the same time, refer to [Mobile Number and Risk Level Retrieval Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-get-risklevel). For details about all scopes supported by the API, please refer to the [scope list](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/FBNFYgvaS4al9zISRIWBpQ/en-us_image_0000002816146935.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=B03A4530187993EE214A78F64E4119957B98C4CF593E1595375CF9BB459DCEF1)

Process description:

1. The atomic service calls the authorization API by passing the required scope and permission. If user authorization is obtained, an authorization code will be returned. If user authorization is not obtained, the process will proceed as follows:
  1. If the riskLevel scope is passed, the authorization API will directly return an authorization code.
  2. If the riskLevel and profile scopes are passed, the authorization screen will be shown. After the user grants authorization, the authorization API will return an authorization code.
2. The atomic service sends the authorization code to its server. Then, the atomic service server uses the client ID, client secret, and authorization code to obtain an access token from the Account Kit server, and uses the access token to obtain the risk level of a HUAWEI ID user.

#### API Description

The table below lists the key APIs for obtaining the risk level of a user. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

| API | Description |
| --- | --- |
| [createAuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createauthorizationwithhuaweiidrequest)(): [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) | Obtains user authorization. Pass the **riskLevel** scope for obtaining the risk level and the **serviceauthcode** permission for obtaining an authorization code to [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest). Then, the authorization code can be obtained from the authorization result. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates an authorization request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the authorization request using a promise. You can parse [AuthorizationWithHuaweiIDCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidcredential) from the [AuthorizationWithHuaweiIDResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidresponse) subclass of [AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse), which contains **authorizedScopes**. This allows you to check whether the risk level authorization is successful. For details about the parsing method, please refer to the sample code in [Atomic Service–Side Development](#atomic-serviceside-development). |

#### Prerequisites

1. Before coding, make sure that you have [configured signing information and added a fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id).
2. Request the required scope before using the capability for obtaining a user's risk level.
  If the scope request is incomplete or rejected, error [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-faq#section1001502014-necessary-scopes-or-permissions-not-requested) will be returned. Request the scope via [accountkit@huawei.com](mailto:accountkit@huawei.com).
  We will respond within 1–2 working days, so please check your email for updates. Provide necessary information based on the email template.
  **Subject**: Request the Scope for Obtaining the Risk Level
  **Body**: Describe the scope you want to request.
  **Company name**: ***
  **Atomic service name**: ***
  **Atomic service package name**: com.***.***
  **App**** ID**: 1****12
  **Client ID**: 1****14
  **Background**: Provide a brief introduction to your atomic service.
  **Application scenario**: Describe the scenario by text, flowchart, or video. If needed, you can use the scenarios of similar atomic services for clearer description.
  **Necessity of the scope**: Please provide the necessity of the scope and information required by the atomic service.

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
  // To obtain the risk level, set the scope as follows.
  authRequest.scopes = ['riskLevel'];
  // To obtain an authorization code, set the permission as follows.
  authRequest.permissions = ['serviceauthcode'];
  // Specify whether user authorization is required. If the value is true and the user has not signed in or granted authorization, the sign-in or authorization screen will be displayed.
  authRequest.forceAuthorization = true;
  // You are advised to use generateRandomUUID to generate the state, which can be used for consistency comparison to prevent cross-site attacks.
  authRequest.state = util.generateRandomUUID();
  ```
3. Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the authorization request, process the authorization result, and parse the authorization result to obtain the authorizedScopes and authorization code.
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
    // When the atomic service attempts to obtain the risk level and UI interaction is involved, you are advised to guide users using the corresponding error code prompts.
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
2. The atomic service server uses the access token to call the API for [obtaining a user's risk level](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel#prototype).
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your atomic service does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, the password is changed, the HUAWEI ID is signed out, or a device is removed from the list of devices already signed in with the HUAWEI ID), the atomic service can call the authorization API again to request user authorization for obtaining an authorization code, and use it to get a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the atomic service server needs to notify the atomic service to call the authorization API again to request user authorization.
3. Based on the obtained user's risk level, the atomic service server determines whether to perform additional verification on the user or intercept the user behavior.
