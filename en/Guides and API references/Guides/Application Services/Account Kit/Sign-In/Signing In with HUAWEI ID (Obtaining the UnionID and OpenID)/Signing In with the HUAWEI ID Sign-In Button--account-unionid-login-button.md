---
title: "Signing In with the HUAWEI ID Sign-In Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-unionid-login-button
fileName: account-unionid-login-button
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Sign-In > Signing In with HUAWEI ID (Obtaining the UnionID and OpenID)"
updated: "2026-12-02 11:49:23"
---
# Signing In with the HUAWEI ID Sign-In Button

#### Use Cases

An app can use the HUAWEI ID sign-in button provided by Account Kit and interact with the app server to obtain the identifiers (UnionID and OpenID) of a HUAWEI ID user. Then, the app can use the two IDs to sign the user in, or bind the two IDs to an in-app account for later sign-in or verification.

The HUAWEI ID sign-in button has three styles, which are text only, logo & text, and logo only, to meet the app's requirements for UI style consistency and flexibility.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/l2Ato2_gTbazZiHbk8YWuQ/en-us_image_0000002800270196.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADE35AEB0D09DB9288B5EE6D19DA769C2FB73F5441E32896D067BCA3E95E944A)

#### Constraints

The capability of signing in with the HUAWEI ID sign-in button is supported on phones, tablets, and PCs/2-in-1 devices. Starting from version 5.1.1(19), it is also supported on TVs.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/dladMRPfQ86hQfpRS4Uj-Q/en-us_image_0000002800110264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D93F91ACD9947C773B5D909E1D9CB72F0B43B7D5C1DC524D75E4E5E6747D2E7)

Relevant designs of the HUAWEI ID sign-in button must comply with [the rules specified here](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344#section2624430102713). The designs that disobey the rules may result in app release failures or user experience issues.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/Jt55wwScSKCzlww6_ZfITw/en-us_image_0000002828550159.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=99FA72BFF6C260E1310CD31D46F502D344E717407325AB628D2F1131549E1C20)

The process is as follows:

1. Call the sign-in button and show the sign-in screen (steps 1 to 3).
  1. After the user launches your app to sign in, set LoginType to LoginType.ID and show the sign-in screen that contains the HUAWEI ID sign-in button. The user taps the button to request authorizing information relevant to their HUAWEI ID.
2. The user taps the sign-in button (steps 4 to 6).
  1. If no HUAWEI ID has signed in, the app shows the screen for HUAWEI ID sign-in. After the user has signed in using a HUAWEI ID, information like an authorization code is returned to the app.
  2. If the HUAWEI ID has signed in, information like the authorization code is directly returned to the app.
3. Associate the user with an in-app account (steps 7 to 16).
  1. The app server uses the authorization code to obtain an access token, and then calls the API for parsing credentials with the access token to obtain user information. Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks.
  2. The app server sends the sign-in credential (SessionId) and UnionID/OpenID to the app. The app then checks whether the user has signed in with a HUAWEI ID based on the UnionID/OpenID.
  3. After verifying the user ID (UnionID/OpenID) and the sign-in credential (SessionId), the app checks whether the user has been associated with the app's system database based on the UnionID/OpenID. If so, the sign-in process is complete. If not, create a new in-app account and bind the UnionID/OpenID to the in-app account.

#### API Description

The key APIs for the HUAWEI ID sign-in button are listed in the table below.

| API | Description |
| --- | --- |
| [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) | HUAWEI ID sign-in button component. Currently, it provides three styles: text only, icon & text, and icon only. If these still fall short of your need, use [Style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#style) of the **BUTTON_CUSTOM** type to customize the text color and background color of the button. |
| [onClickLoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#onclickloginwithhuaweiidbutton)(callback: AsyncCallback<[HuaweiIDCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#huaweiidcredential)>): [LoginWithHuaweiIDButtonController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttoncontroller) | Registers a callback triggered for the sign-in result related to the HUAWEI ID sign-in button. This API returns the result asynchronously through a callback. |
| [setAgreementStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#setagreementstatus)(agreementStatus: [AgreementStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#agreementstatus)): [LoginWithHuaweiIDButtonController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttoncontroller) | Sets the agreement signing status. If HUAWEI ID sign-in is allowed only after the user accepts the agreements, set the agreement status to **NOT_ACCEPTED** first, and change the status to **ACCEPTED** after the agreements are accepted. |

The above APIs must be called within the lifecycle of a page or custom component.

#### Prerequisites

Before coding, make sure that you have [configured the signing information and fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id). No additional scope or permission needs to be requested for the scenario described in this topic.

#### App-Side Development

1. Import the [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) module and related common modules.
  ```
  import { LoginWithHuaweiIDButton, loginComponentManager } from '@kit.AccountKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) to display the HUAWEI ID sign-in button. After the user taps the button, your app obtains an authorization code and ID token and sends them to your app server. For details, please refer to steps **a** and **b** in [Development for App-App Server Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#development-for-app-app-server-interaction). Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks. The app can obtain the public key provided by the Account Kit server from the public address and verify the signature and necessary information in the ID token to prove that they are not tampered with. For details about how to parse the ID token, please refer to [Parsing and Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-12#parsing-and-verification).
  ```
  @Entry
  @Component
  struct PreviewLoginButtonPage {
    // Construct the controller of the LoginWithHuaweiIDButton component.
    controller: loginComponentManager.LoginWithHuaweiIDButtonController =
      new loginComponentManager.LoginWithHuaweiIDButtonController()
        .onClickLoginWithHuaweiIDButton((error: BusinessError, response: loginComponentManager.HuaweiIDCredential) => {
          if (error) {
            this.dealAllError(error);
            return;
          }
  
          if (response) {
            hilog.info(0x0000, 'testTag', 'Succeeded in getting response.');
            const authorizationCode = response.authorizationCode;
            // Logic for processing authorizationCode.
          }
        });
  
    // Handle the error.
    dealAllError(error: BusinessError): void {
      hilog.error(0x0000, 'testTag',
        `Failed to login, errorCode is ${error.code}, errorMessage is ${error.message}`);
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
      } else if (error.code === ErrorCode.ERROR_CODE_AGREEMENT_STATUS_NOT_ACCEPTED) {
        // The user does not accept the agreements.
      } else {
        // Failed to sign in. Try another way.
      }
    }
  
    build() {
      Column() {
        Column() {
          Column() {
            LoginWithHuaweiIDButton({
              params: {
                // Style supported by LoginWithHuaweiIDButton.
                style: loginComponentManager.Style.BUTTON_RED,
                // Set the HUAWEI ID sign-in button to the loading state while the user is signing in.
                extraStyle: {
                  buttonStyle: new loginComponentManager.ButtonStyle().loadingStyle({
                    show: true
                  })
                },
                // Rounded corner radius of LoginWithHuaweiIDButton.
                borderRadius: 24,
                // Sign-in type supported by LoginWithHuaweiIDButton.
                loginType: loginComponentManager.LoginType.ID,
                // The button style of LoginWithHuaweiIDButton can follow system settings (dark/light mode).
                supportDarkMode: true
              },
              controller: this.controller
            })
          }
          .height(40)
        }.width('100%')
      }
      .justifyContent(FlexAlign.Center)
      .constraintSize({ minHeight: '100%' })
      .margin({
        left: 16,
        right: 16
      })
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
    ERROR_CODE_REQUEST_REFUSE = 1001500002,
    // The user does not accept the agreements.
    ERROR_CODE_AGREEMENT_STATUS_NOT_ACCEPTED = 1005300001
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
