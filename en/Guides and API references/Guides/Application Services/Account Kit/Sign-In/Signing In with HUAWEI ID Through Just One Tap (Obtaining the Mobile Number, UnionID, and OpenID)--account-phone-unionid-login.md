---
title: "Signing In with HUAWEI ID Through Just One Tap (Obtaining the Mobile Number, UnionID, and OpenID)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login
fileName: account-phone-unionid-login
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Sign-In"
updated: "2026-12-02 11:48:39"
---
# Signing In with HUAWEI ID Through Just One Tap (Obtaining the Mobile Number, UnionID, and OpenID)

#### Overview

Account Kit, which is built on the [OAuth 2.0](https://oauth.net/2/) and [OpenID Connect](https://openid.net/connect/) protocols, enables an app to easily obtain HUAWEI ID users' identifiers and mobile numbers through one-tap sign-in, facilitating the establishment of a user system within the app.

**Advantages:**

- Leveraging the security and convenience of HUAWEI IDs, users can sign in without entering account names and passwords, eliminating the need for complex security verifications. This streamlines the sign-in process and enhances the conversion rate.
- System-verified mobile numbers are provided to link with existing app users.
- A consistent sign-in experience is delivered across phones, tablets, PCs/2-in-1 devices, and TVs.

#### Use Cases

If an app needs to obtain both the user's mobile number and UnionID to complete the sign-in process, Account Kit provides a one-tap HUAWEI ID sign-in button that can retrieve both pieces of information simultaneously. The app can embed this sign-in button directly into its own sign-in screen. When a user taps the button, the app can then fetch the user's mobile number and UnionID to implement the sign-in. If a device already has a HUAWEI ID signed in and the HUAWEI ID has been associated with a mobile number, one-tap sign-in to an app with the HUAWEI ID will obtain the mobile number even if the device does not have any SIM card.

1. One-tap sign-in with a child account:
  When a user tries to sign in with a child account, touching the one-tap HUAWEI ID sign-in button will trigger the parental verification process provided by Account Kit by default. (The verification page provided by Account Kit cannot be customized currently.) After the verification is complete, the user's identity and mobile number can be obtained. Currently, child accounts are not supported on TVs.
2. About mobile number verification:
  Account Kit calls the system capability to obtain the mobile number of the SIM card in the device where a HUAWEI ID has signed in and verify the obtained mobile number against the mobile number bound to the HUAWEI ID. (Mobile data from a SIM card is not required as long as a network connection is available.) Upon a user touching the one-tap HUAWEI ID sign-in button, the app will verify HUAWEI ID SMS verification records of the bound mobile number. If a successful verification within the past 90 days is found, the bound mobile number will be returned. Otherwise, the app will initiate the default SMS verification process provided by Account Kit (using Account Kit's non-customizable verification screen) to ensure the returned mobile number is correctly verified.

#### Constraints

1. Ensure that your app meets the mobile number usage requirements in [Regulations on the Scope of Necessary Personal Information for Common Types of Mobile Internet Applications](https://appinchina.co/government-documents/notice-on-issuing-the-regulations-on-the-scope-of-necessary-personal-information-for-common-types-of-mobile-internet-applications/).
2. To use the one-tap HUAWEI ID sign-in function, the user must first agree to the [HUAWEI ID User Authentication Agreement](https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US). Upon a tap on the [HUAWEI ID User Authentication Agreement](https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US) link, redirect the user to [https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US](https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US) in light mode and to [https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US&bgmode=black](https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US&bgmode=black) in dark mode.
3. After obtaining the user's mobile number with their consent, use it appropriately based on specific service requirements and implement additional security measures as needed. For example, check whether the obtained mobile number was previously assigned.
4. The one-tap HUAWEI ID sign-in function is available only to users in the Chinese mainland.
5. The one-tap HUAWEI ID sign-in capability is supported on phones, tablets, and PCs/2-in-1 devices. Starting from version 5.1.1(19), it is also supported on TVs.
6. One-tap sign-in with a HUAWEI ID is available only to enterprise developers. For individual developers, only [sign-in with a HUAWEI ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-unionid-login-button) and [silent sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-silent-login) are supported.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/kum529hlQe6kwfuET_zHuA/en-us_image_0000002828550153.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A715F1130E9B15CF92052523282B683FC31130234E4B895B28E90C77F31F33C7)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/HNqkO9JYTE-GFSVg4APnPA/en-us_image_0000002828670081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DB5C1979C70CBE927723F2B9F5165FBA7F10C1E17151A95643891E2C1433CA1)

#### Sign-In UI Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/4hd-RmB_SGeibCJVUCOHMg/en-us_image_0000002800270192.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0CC41BF2BA050612FFD543787F234D91D16960A4E366FC426B0761177A66588)

The sign-in process design and sign-in UI design related to the one-tap sign-in button must comply with the [rules specified here](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344#section41792374210). For the second design under **Sign-In Process Design**, implement the HUAWEI logo button according to **Style 3: logo-only buttons** in [Visual Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344#section61791745172816). The designs that disobey the rules may result in app release failures or user experience issues. For details about the style of the one-tap sign-in button, please refer to [Style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#style).

#### Scenario Design

The one-tap HUAWEI ID sign-in capability involves multiple scenarios and different processes, which you can implement based on your actual needs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/R4AsF6xoS0yjKhM0rNmvdw/en-us_image_0000002800110260.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD4D972F96AC08747E4970E0FAE6B72A8F25BCE6A2697594A932D0854CEC8F99)

**Associating the UnionID/OpenID and mobile number with an account in an app will bring more benefits,** such as [silent sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-silent-login), [access to HUAWEI ID user information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-user-info-overview), and [retrieval of the HUAWEI ID risk level](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-byquicklogin), implementing a seamless, secure sign-in experience free of user operations.

#### Service Process

#### First-Time Sign-in

If your app has not integrated HUAWEI ID sign-in before and there is no app account signed in via HUAWEI ID, implement one-tap HUAWEI ID sign-in as follows.

**Figure 1** One-tap HUAWEI ID sign-in process (for a user who has not signed in before)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/HA0I86cgT_Gy11kp5LodVg/en-us_image_0000002828550155.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=91DB77EF968AEEEC5B094BBFB8FCEE968204107F610E4E8A7BD0B0D8EF0B6B43)

The process is as follows:

1. Make preparations (steps 1 to 4):
  1. After the user launches your app, the app calls AuthorizationWithHuaweiIDRequest with scope set to quickLoginAnonymousPhone to request an anonymous mobile number. If the returned anonymous mobile number is empty, show other sign-in options.
    Implement a timeout mechanism for the process of obtaining an anonymous mobile number. Set a timeout interval for your app based on actual scenarios. A 5-second timeout interval is recommended to ensure a good user experience.
  2. If the HUAWEI ID has not signed in and the app calls AuthorizationWithHuaweiIDRequest to request authorization, 1001502001 User Has Not Signed In to HUAWEI ID will be returned. In this case, show other sign-in options.
2. Show the one-tap sign-in screen (step 5):
  1. Show the obtained anonymous mobile number on the screen, configure a privacy agreement, set the sign-in button type to LoginType.QUICK_LOGIN, and show the one-tap sign-in screen that contains the LoginWithHuaweiIDButton component. Implement risk control according to actual sign-in scenarios. Pass the risk level (obtained through the API for obtaining the risk level through one-tap HUAWEI ID sign-in) through a component parameter, and perform risk control on malicious accounts accordingly to improve the security level of your app.
3. Tap the one-tap sign-in button to associate a user's credentials with their account within the app (steps 6 to 16):
  1. After the user accepts the agreement and taps the one-tap HUAWEI ID sign-in button, the app will obtain data such as the authorization code from HuaweiIDCredential.
  2. The app sends the obtained authorization code to the app server. Then, the app server uses the authorization code to call the /oauth2/v6/quickLogin/getPhoneNumber API for obtaining a user's complete mobile number, UnionID, and OpenID.
  3. The app associates the mobile number, UnionID, and OpenID with the user account to complete user sign-in.

#### (Optional) Non-First-Time Sign-in

If the app has integrated HUAWEI ID sign-in, and there is an app account once signed in via HUAWEI ID (that is, the user is already associated with the app's system database according to the UnionID/OpenID), perform your development as follows.

**Figure 2** One-tap HUAWEI ID sign-in process (for a user who has signed in before)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/3qGW5tVuScaGg2wnBN2k3A/en-us_image_0000002828670083.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=47DCB5B4FD1B1910B0EDACDD929DDFF61E505CFDBDABE8C0467177756E455C20)

The process is as follows:

1. The app calls [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) to obtain the authorization code in [AuthorizationWithHuaweiIDResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidresponse).
2. The app server uses the authorization code to call the [/oauth2/v6/quickLogin/getPhoneNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-quicklogin-by-code#prototype) API for obtaining user information. Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks.
3. After verifying the user ID (UnionID/OpenID) and the sign-in credential (**SessionId**), the app checks whether the user has been associated with the app's system database based on the UnionID/OpenID. If so, take appropriate measures based on risk control requirements, security considerations, and service scenarios. For example, display the associated HUAWEI ID, so the user can choose whether to sign in using the HUAWEI ID, or execute silent sign-in, freeing the user from the sign-in process.

#### API Description

The key APIs for the one-tap HUAWEI ID sign-in button are listed in the table below.

| API | Description |
| --- | --- |
| [createAuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createauthorizationwithhuaweiidrequest)(): [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) | Obtains user authorization. Pass the **quickLoginAnonymousPhone** scope required for one-tap HUAWEI ID sign-in to [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest). Then, the user's anonymous mobile number and authorization code can be obtained from the authorization result. |
| [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#constructor)(context?: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)) | Creates an authorization request controller. |
| [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1)(request: [AuthenticationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationrequest)): Promise<[AuthenticationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationresponse)> | Executes the authorization request using a promise. |
| [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) | HUAWEI ID sign-in button component. This component supports one-tap HUAWEI ID sign-in only in plain text style. You can adjust parameters such as the button size and rounded corners to adapt to the HarmonyOS app sign-in UI. Additionally, you can use **BUTTON_CUSTOM** of [Style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#style) to define the text color and background color of the button. |
| [onClickLoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#onclickloginwithhuaweiidbutton-1)(callback: AsyncCallback<[HuaweiIDCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#huaweiidcredential)>): [LoginWithHuaweiIDButtonController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttoncontroller) | Registers a callback triggered to return the result of one-tap HUAWEI ID sign-in. |
| [setAgreementStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#setagreementstatus)(agreementStatus: [AgreementStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#agreementstatus)): [LoginWithHuaweiIDButtonController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttoncontroller) | Sets the agreement signing status. Before the user accepts the agreement, its status is set to NOT_ACCEPTED. After the user accepts the agreement, its status is set to ACCEPTED and then the user can sign in with HUAWEI ID. |
| [onClickEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#onclickevent)(callback: AsyncCallback<[ClickEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#clickevent)>): [LoginWithHuaweiIDButtonController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttoncontroller) | Registers a callback triggered for a tap event related to the one-tap HUAWEI ID sign-in button. |
| [continueLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#continuelogin)(callback: AsyncCallback<void>): [LoginWithHuaweiIDButtonController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttoncontroller) | Callback triggered when a user taps the accept & sign-in button in the agreement dialog box. |

The above APIs must be called within the lifecycle of a page or custom component.

#### Prerequisites

1. Make [necessary preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions).
  Configure signing information and add a fingerprint. Otherwise, error [1001500001](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1) will be returned, indicating that the app's certificate fingerprint fails the verification.
  If the scope for one-tap HUAWEI ID sign-in is not requested, error code [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2) will be returned.
2. If [code obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation-guide) is enabled for your app, you need to configure the obfuscation trustlist for the **quickLoginAnonymousPhone** attribute obtained from the code of your app project to prevent the attribute from being obfuscated during compilation of the release package. Otherwise, an anonymous mobile number cannot be obtained. Add the following information to the **obfuscation-rules.txt** file of the module that contains the API for obtaining an anonymous mobile number:
  ```
  # If property obfuscation is enabled, you need to add the quickLoginAnonymousPhone property to the trustlist to prevent it from being obfuscated.
  -enable-property-obfuscation
  -keep-property-name
  quickLoginAnonymousPhone
  ```

#### App-Side Development

You can refer to the following content to build your custom implementation. Alternatively, you can use the sample code provided by Account Kit for popular third-party frameworks (Flutter, H5, React Native, and uni-app) to integrate HUAWEI ID one-tap sign-in. For details, see [Integrating One-Tap HUAWEI ID Sign-In Using a Third-Party Development Framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-18).

#### First-Time Sign-in

1. Import the required modules.
  Import the [authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication) module and related common modules of Account Kit.
  ```
  import { authentication } from '@kit.AccountKit';
  import { util } from '@kit.ArkTS';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Obtain the anonymous mobile number.
  Call [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) of the [authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication) module to obtain the anonymous mobile number of a HUAWEI ID user. The anonymous mobile number will be displayed on the sign-in screen.
  forceAuthorization must be set to false.
  Check which of the following responses you received and act accordingly based on the descriptions below.
  (1) If an ArkTS error code is returned, you can refer to the table below to handle different error codes.
  **Table 1** Errors involved in obtaining an anonymous mobile number
  | Error Code | Description | Solution |
  | --- | --- | --- |
  | 1001502001 | The user has not signed in with their HUAWEI ID. | Show other ways to sign in. |
  | 1001502005 | Network error. | Prompt the user to check the network status and try again. |
  | 1001502009 | Internal error. | Show other ways to sign in. |
  | 1001502014 | The app does not have the required scopes or permissions. | Resolve the issue according to the instructions in [1001502014 Necessary Scopes Not Requested](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2). |
  | 1001500001 | The certificate fingerprint of the app fails to be verified. | Resolve the issue according to the instructions in [1001500001 Fingerprint Certificate Verification Failure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1). |
  | 1001500002 | Repeated request. | No further action is needed. |
  | 1001500003 | The scopes or permissions are not supported. | 1. The HUAWEI ID user is registered in a region outside of the Chinese mainland. In this case, the app should display alternative sign-in methods. 2. TV devices are supported starting from version 5.1.1(19). On other versions, users can sign in [using their HUAWEI IDs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-unionid-login-button). |
  | 12300001 | System service error. | Show other ways to sign in. |
  (2) If the obtained anonymous mobile number is empty, it indicates that there is no mobile number bound to the HUAWEI ID, the app has not requested the relevant scope, or the scope has not taken effect. In this case, the app needs to show the sign-in screen with other sign-in options.
  (3) If [code obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation-guide) is enabled, add the **quickLoginAnonymousPhone** property to the trustlist to prevent it from being obfuscated.
  ```
    async getQuickLoginAnonymousPhone(): Promise<string> {
      // Create an authorization request and set parameters.
      const authRequest = new authentication.HuaweiIDProvider().createAuthorizationWithHuaweiIDRequest();
      // To obtain an anonymous mobile number, pass the quickLoginAnonymousPhone scope. You must apply for the one-tap HUAWEI ID sign-in scope beforehand, or error code 1001502014 will be returned.
      authRequest.scopes = ['quickLoginAnonymousPhone'];
      // It is recommended to use generateRandomUUID to generate the state, which can be used for consistency checks to prevent cross-site attacks.
      authRequest.state = util.generateRandomUUID();
      // In the one-tap HUAWEI ID sign-in scenario, this parameter must be set to false.
      authRequest.forceAuthorization = false;
      const controller = new authentication.AuthenticationController();
      let quickLoginAnonymousPhone: string = '';
      // ...
      try {
        await controller.executeRequest(authRequest)
          .then((response: authentication.AuthorizationWithHuaweiIDResponse) => {
            // The anonymous mobile number is obtained.
            quickLoginAnonymousPhone = response.data?.extraInfo?.quickLoginAnonymousPhone as string;
            // ...
            if (quickLoginAnonymousPhone) {
              hilog.info(0x0000, 'testTag', 'Succeeded in authentication.');
              // ...
              return quickLoginAnonymousPhone;
            }
            hilog.info(0x0000, 'testTag', 'Succeeded in authentication. AnonymousPhone is empty.');
            // ...
            // If no anonymous mobile number is obtained, the app needs to display other sign-in options.
            return quickLoginAnonymousPhone;
          })
          .catch((error: BusinessError) => {
            this.dealAllError(error);
          })
        return quickLoginAnonymousPhone;
      } catch (error) {
        this.dealAllError(error);
        return quickLoginAnonymousPhone;
      }
    }
  
    // Handle the error.
    dealAllError(error: BusinessError): void {
      hilog.error(0x0000, 'testTag',
        `Failed to get quickLoginAnonymousPhone, errorCode is ${error.code}, errorMessage is ${error.message}`);
      // In sign-in scenarios involving UI interactions, it is advised to guide users with the following error code prompts:
      if (error.code === ErrorCode.ERROR_CODE_LOGIN_OUT) {
        // HUAWEI ID not signed in. The app needs to display other sign-in options.
      } else if (error.code === ErrorCode.ERROR_CODE_NETWORK_ERROR) {
        // Network error. Check the network connection and try again.
      } else if (error.code === ErrorCode.ERROR_CODE_INTERNAL_ERROR) {
        // Sign-in fails. The app needs to display other sign-in options.
      } else if (error.code === ErrorCode.ERROR_CODE_SYSTEM_SERVICE) {
        // System service error. The app needs to display other sign-in options.
      } else if (error.code === ErrorCode.ERROR_CODE_REQUEST_REFUSE) {
        // Repeated request. No further action is needed.
      } else {
        // Sign-in fails. The app needs to display other sign-in options.
      }
    }
    // ...
    export enum ErrorCode {
      // No HUAWEI ID has been signed in.
      ERROR_CODE_LOGIN_OUT = 1001502001,
      // Network error.
      ERROR_CODE_NETWORK_ERROR = 1001502005,
      // Internal error.
      ERROR_CODE_INTERNAL_ERROR = 1001502009,
      // System service exception.
      ERROR_CODE_SYSTEM_SERVICE = 12300001,
      // Repeated request.
      ERROR_CODE_REQUEST_REFUSE = 1001500002
    }
  ```
3. Show the screen for one-tap sign-in with a HUAWEI ID and obtain an authorization code.
  Assign the obtained anonymous mobile number to the **quickLoginAnonymousPhone** variable in the code for the **QuickLoginButtonComponent** component. Call [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) to implement the sign-in UI of your app, and display the HUAWEI ID sign-in button and the **HUAWEI ID User Authentication Agreement** link. (Implement redirection with a link provided by Account Kit. For details, please refer to point 2 in [Constraints](#constraints).) After the user accepts the agreement and touches the one-tap HUAWEI ID sign-in button, an authorization code will be obtained. Your app sends the code to the app server to obtain user information (the complete mobile number, UnionID, and OpenID). Using an authorization code to retrieve user information can effectively prevent security risks caused by data traversal, identity spoofing, replay attacks, and other forms of cyberattacks.
  ```
  import { loginComponentManager, LoginWithHuaweiIDButton } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { connection } from '@kit.NetworkKit';
  
  @Component
  struct QuickLoginComponent {
    // Use the anonymous mobile number obtained in step 2 here.
    @State quickLoginAnonymousPhone: string = '';
  
    build() {
      if (this.quickLoginAnonymousPhone) {
        QuickLoginButtonComponent({
          quickLoginAnonymousPhone: this.quickLoginAnonymousPhone
        })
      } else {
        // If the obtained mobile number authorized by the user is empty, implement a sign-in screen with other sign-in options as needed.
      }
    }
  }
  
  @Component
  struct QuickLoginButtonComponent {
    logTag: string = 'QuickLoginButtonComponent';
    domainId: number = 0x0000;
    @State quickLoginAnonymousPhone: string = '';
    // Indicates whether the agreements are accepted.
    @State isSelected: boolean = false;
    // Link to the HUAWEI ID User Authentication Agreement. The link here is only an example. For maintainability and security reasons, you are not advised to hardcode the domain name locally during actual development.
    private static USER_AUTHENTICATION_PROTOCOL: string =
      'https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US';
    private static USER_SERVICE_TAG = 'User Service Agreement';
    private static PRIVACY_TAG = 'Privacy Statement';
    private static USER_AUTHENTICATION_TAG = 'HUAWEI ID User Authentication Agreement';
    // Define the agreements displayed for LoginWithHuaweiIDButton, including the User Service Agreement, Privacy Statement, and HUAWEI ID User Authentication Agreement.
    privacyText: loginComponentManager.PrivacyText[] = [{
      text: 'I have read and agree to the ',
      type: loginComponentManager.TextType.PLAIN_TEXT
    }, {
      text: 'User Service Agreement, ',
      tag: QuickLoginButtonComponent.USER_SERVICE_TAG,
      type: loginComponentManager.TextType.RICH_TEXT
    }, {
      text: 'Privacy Statement, ',
      tag: QuickLoginButtonComponent.PRIVACY_TAG,
      type: loginComponentManager.TextType.RICH_TEXT
    }, {
      text: 'and ',
      type: loginComponentManager.TextType.PLAIN_TEXT
    }, {
      text: 'HUAWEI ID User Authentication Agreement',
      tag: QuickLoginButtonComponent.USER_AUTHENTICATION_TAG,
      type: loginComponentManager.TextType.RICH_TEXT
    }, {
      text: '. ',
      type: loginComponentManager.TextType.PLAIN_TEXT
    }];
    // Construct the controller of the LoginWithHuaweiIDButton component.
    controller: loginComponentManager.LoginWithHuaweiIDButtonController =
      new loginComponentManager.LoginWithHuaweiIDButtonController()
        /**
         * With a custom sign-in UI, when a user does not accept the agreements, the app needs to set the agreement status to NOT_ACCEPTED,
         * and change the status to ACCEPTED after the user accepts the agreements. One-tap HUAWEI ID sign-in is available only when the agreement status is ACCEPTED.
         */
        .setAgreementStatus(loginComponentManager.AgreementStatus.NOT_ACCEPTED)
        .onClickLoginWithHuaweiIDButton((error: BusinessError | undefined,
          response: loginComponentManager.HuaweiIDCredential) => {
          this.handleLoginWithHuaweiIDButton(error, response);
        })
        .onClickEvent((error: BusinessError, clickEvent: loginComponentManager.ClickEvent) => {
          if (error) {
            hilog.error(this.domainId, this.logTag,
              `onClickEvent error. errCode is ${error.code}, errMessage is ${error.message}`);
            return;
          }
          hilog.info(this.domainId, this.logTag, `onClickEvent clickEvent: ${clickEvent}`);
          // Set the button to a disabled state, and re-enable it once the service logic has completed.
          this.controller.setEnabled(false);
        });
    agreementDialog: CustomDialogController = new CustomDialogController({
      builder: AgreementDialog({
        privacyText: this.privacyText,
        cancel: () => {
          this.agreementDialog.close();
          this.controller.setAgreementStatus(loginComponentManager.AgreementStatus.NOT_ACCEPTED);
        },
        confirm: () => {
          this.agreementDialog.close();
          this.isSelected = true;
          this.controller.setAgreementStatus(loginComponentManager.AgreementStatus.ACCEPTED);
          // Call this method to complete accepting the agreements and signing in at the same time. There is no need to tap the sign-in button again.
          this.controller.continueLogin((error: BusinessError) => {
            if (error) {
              hilog.error(this.domainId, this.logTag,
                `Failed to login with agreementDialog. errCode is ${error.code}, errMessage is ${error.message}`);
            } else {
              hilog.info(this.domainId, this.logTag,
                'Succeeded in clicking agreementDialog continueLogin.');
            }
          });
        },
        clickHyperlinkText: () => {
          this.agreementDialog.close();
          this.jumpToPrivacyWebView();
        }
      }),
      autoCancel: false,
      alignment: DialogAlignment.Center
    });
  
    // Toast message.
    showToast(resource: string) {
      try {
        this.getUIContext().getPromptAction().showToast({
          message: resource,
          duration: 2000
        });
      } catch (error) {
        const message = (error as BusinessError).message;
        const code = (error as BusinessError).code;
        hilog.error(this.domainId, this.logTag, `showToast args  errCode is ${code}, errMessage is ${message}`);
      }
    }
  
    // Redirect to the HUAWEI ID User Authentication Agreement page. This page needs to be configured in the main_pages.json file of the project.
    jumpToPrivacyWebView() {
      try {
        // The ohos.permission.GET_NETWORK_INFO permission must be configured in the module.json5 file.
        const checkNetConn = connection.hasDefaultNetSync();
        if (!checkNetConn) {
          this.showToast('Service or network exception. Try again later.');
          return;
        }
      } catch (error) {
        const message = error.message as string;
        const code = error.code as string;
        hilog.error(0x0000, 'testTag', `Failed to hasDefaultNetSync, errCode is ${code}, errMessage is ${message}`);
      }
      this.getUIContext().getRouter().pushUrl({
        // Configure the ohos.permission.INTERNET network permission in the module.json5 file.
        url: 'pages/WebPage',
        params: {
          isFromDialog: true,
          url: QuickLoginButtonComponent.USER_AUTHENTICATION_PROTOCOL
        }
      }, (err) => {
        if (err) {
          hilog.error(this.domainId, this.logTag,
            `Failed to jumpToPrivacyWebView, errCode is ${err.code}, errMessage is ${err.message}`);
        }
      });
    }
  
    handleLoginWithHuaweiIDButton(error: BusinessError | undefined,
      response: loginComponentManager.HuaweiIDCredential) {
      if (error) {
        hilog.error(this.domainId, this.logTag,
          `Failed to login with LoginWithHuaweiIDButton. errCode is ${error.code}, errMessage is ${error.message}`);
        if (error.code === ErrorCode.ERROR_CODE_NETWORK_ERROR) {
          this.getUIContext().showAlertDialog(
            {
              message: 'No Internet connection. Check your network settings.',
              offset: { dx: 0, dy: -12 },
              alignment: DialogAlignment.Bottom,
              autoCancel: false,
              confirm: {
                value: 'OK',
                action: () => {
                  // You can specify the service logic here to handle the scenario where the user taps the OK button.
                }
              }
            }
          );
        } else if (error.code === ErrorCode.ERROR_CODE_AGREEMENT_STATUS_NOT_ACCEPTED) {
          // If a user does not accept the agreements, an agreement dialog box will be displayed. This callback method is recommended.
          this.agreementDialog.open();
        } else if (error.code === ErrorCode.ERROR_CODE_LOGIN_OUT) {
          // Message displayed when no HUAWEI ID is signed in.
          this.showToast('HUAWEI ID not signed in. Try again.');
        } else if (error.code === ErrorCode.ERROR_CODE_NOT_SUPPORTED) {
          // Message displayed when the scope or permission is not supported.
          this.showToast('Unsupported scope or permission.');
        } else if (error.code === ErrorCode.ERROR_CODE_PARAMETER_ERROR) {
          // Parameter error message.
          this.showToast('Parameter error.');
        } else if (error.code === ErrorCode.ERROR_CODE_USER_CANCEL) {
          // Operation canceled by the user. No further handling required.
        } else {
          // Messages displayed upon other exceptions.
          this.showToast('Service or network exception. Try again later.');
        }
        this.controller.setEnabled(true);
        return;
      }
      try {
        if (this.isSelected) {
          if (response) {
            hilog.info(this.domainId, this.logTag, 'Succeeded in clicking LoginWithHuaweiIDButton.');
            // Use the information below as needed.
            const authCode = response.authorizationCode;
          }
        } else {
          this.agreementDialog.open();
        }
      } catch (err) {
        hilog.error(this.domainId, this.logTag,
          `Failed to login with LoginWithHuaweiIDButton, errCode: ${err.code}, errMessage: ${err.message}`);
        this.getUIContext().showAlertDialog(
          {
            message: 'Service or network exception. Try again later.',
            offset: { dx: 0, dy: -12 },
            alignment: DialogAlignment.Bottom,
            autoCancel: false,
            confirm: {
              value: 'OK',
              action: () => {
                // You can specify the service logic here to handle the scenario where the user taps the OK button.
              }
            }
          }
        );
      } finally {
        this.controller.setEnabled(true);
      }
    }
  
    build() {
      Scroll() {
        Column() {
          Column() {
            Column() {
              // This is a sample icon. You can replace it with a real icon to ensure proper compilation and execution.
              Image($r('app.media.app_icon'))
                .width(48)
                .height(48)
                .draggable(false)
                .copyOption(CopyOptions.None)
                .onComplete(() => {
                  hilog.info(this.domainId, this.logTag, 'appIcon loading success.');
                })
                .onError(() => {
                  hilog.error(this.domainId, this.logTag, 'appIcon loading fail.');
                })
  
              Text($r('app.string.app_name'))
                .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
                .fontWeight(FontWeight.Bold)
                .maxFontSize($r('sys.float.ohos_id_text_size_headline8'))
                .minFontSize($r('sys.float.ohos_id_text_size_body1'))
                .maxLines(1)
                .fontColor($r('sys.color.ohos_id_color_text_primary'))
                .constraintSize({ maxWidth: '100%' })
                .margin({
                  top: 12
                })
  
              Text('App description')
                .fontSize($r('sys.float.ohos_id_text_size_body2'))
                .fontColor($r('sys.color.ohos_id_color_text_secondary'))
                .fontFamily($r('sys.string.ohos_id_text_font_family_regular'))
                .fontWeight(FontWeight.Regular)
                .constraintSize({ maxWidth: '100%' })
                .margin({
                  top: 8
                })
            }.margin({
              top: 100
            })
  
            Column() {
              Text(this.quickLoginAnonymousPhone)
                .fontSize(36)
                .fontColor($r('sys.color.ohos_id_color_text_primary'))
                .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
                .fontWeight(FontWeight.Bold)
                .lineHeight(48)
                .textAlign(TextAlign.Center)
                .maxLines(1)
                .constraintSize({ maxWidth: '100%', minHeight: 48 })
  
              Text('Mobile number bound to a HUAWEI ID')
                .fontSize($r('sys.float.ohos_id_text_size_body2'))
                .fontColor($r('sys.color.ohos_id_color_text_secondary'))
                .fontFamily($r('sys.string.ohos_id_text_font_family_regular'))
                .fontWeight(FontWeight.Regular)
                .lineHeight(19)
                .textAlign(TextAlign.Center)
                .maxLines(1)
                .constraintSize({ maxWidth: '100%' })
                .margin({
                  top: 8
                })
            }.margin({
              top: 64
            })
  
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
                  loginType: loginComponentManager.LoginType.QUICK_LOGIN,
                  // The button style of LoginWithHuaweiIDButton can follow system settings (dark/light mode).
                  supportDarkMode: true
                },
                controller: this.controller
              })
            }
            .height(40)
            .margin({
              top: 56
            })
  
            Column() {
              Button({
                type: ButtonType.Capsule,
                stateEffect: true
              }) {
                Text('Other ways to sign in')
                  .fontColor($r('sys.color.ohos_id_color_text_primary_activated'))
                  .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
                  .fontWeight(FontWeight.Medium)
                  .fontSize($r('sys.float.ohos_id_text_size_button1'))
                  .focusable(true)
                  .focusOnTouch(true)
                  .textOverflow({ overflow: TextOverflow.Ellipsis })
                  .maxLines(1)
                  .padding({ left: 8, right: 8 })
              }
              .fontColor($r('sys.color.ohos_id_color_text_primary_activated'))
              .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
              .fontWeight(FontWeight.Medium)
              .backgroundColor($r('sys.color.ohos_id_color_button_normal'))
              .focusable(true)
              .focusOnTouch(true)
              .constraintSize({ minHeight: 40 })
              .width('100%')
              .onClick(() => {
                hilog.info(this.domainId, this.logTag, 'click optionalLoginButton.');
              })
            }.margin({ top: 16 })
          }.width('100%')
  
          Row() {
            Row() {
              Checkbox({ name: 'privacyCheckbox', group: 'privacyCheckboxGroup' })
                .width(24)
                .height(24)
                .focusable(true)
                .focusOnTouch(true)
                .margin({ top: 0 })
                .select(this.isSelected)
                .onChange((value: boolean) => {
                  if (value) {
                    this.isSelected = true;
                    this.controller.setAgreementStatus(loginComponentManager.AgreementStatus.ACCEPTED);
                  } else {
                    this.isSelected = false;
                    this.controller.setAgreementStatus(loginComponentManager.AgreementStatus.NOT_ACCEPTED);
                  }
                  hilog.info(this.domainId, this.logTag, `agreementChecked: ${value}`);
                })
            }
  
            Row() {
              Text() {
                ForEach(this.privacyText, (item: loginComponentManager.PrivacyText) => {
                  if (item?.type === loginComponentManager.TextType.PLAIN_TEXT && item?.text) {
                    Span(item?.text)
                      .fontColor($r('sys.color.ohos_id_color_text_secondary'))
                      .fontFamily($r('sys.string.ohos_id_text_font_family_regular'))
                      .fontWeight(FontWeight.Regular)
                      .fontSize($r('sys.float.ohos_id_text_size_body3'))
                  } else if (item?.type === loginComponentManager.TextType.RICH_TEXT && item?.text) {
                    Span(item?.text)
                      .fontColor($r('sys.color.ohos_id_color_text_primary_activated'))
                      .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
                      .fontWeight(FontWeight.Medium)
                      .fontSize($r('sys.float.ohos_id_text_size_body3'))
                      .onClick(() => {
                        // The app needs to implement the agreement redirection logic based on item.tag.
                        hilog.info(this.domainId, this.logTag, `click privacy text tag: ${item.tag}`);
                        // HUAWEI ID User Authentication Agreement
                        if (item.tag === QuickLoginButtonComponent.USER_AUTHENTICATION_TAG) {
                          this.jumpToPrivacyWebView();
                        }
                      })
                  }
                }, (item: loginComponentManager.PrivacyText) => item.text.toString())
              }
              .width('100%')
            }
            .margin({ left: 12 })
            .layoutWeight(1)
            .constraintSize({ minHeight: 24 })
          }
          .alignItems(VerticalAlign.Top)
          .margin({
            top: 16,
            bottom: 16
          })
        }
        .justifyContent(FlexAlign.SpaceBetween)
        .constraintSize({ minHeight: '100%' })
        .margin({
          left: 16,
          right: 16
        })
      }
      .width('100%')
      .height('100%')
    }
  }
  
  @CustomDialog
  export struct AgreementDialog {
    logTag: string = 'AgreementDialog';
    domainId: number = 0x0000;
    dialogController?: CustomDialogController;
    cancel: () => void = () => {
      // You can specify the service logic here to handle the scenario where the user taps the Cancel button.
    };
    confirm: () => void = () => {
      // You can specify the service logic here to handle the scenario where the user taps the Accept & sign in button.
    };
    clickHyperlinkText: () => void = () => {
      // You can specify the service logic here to handle the scenario where the user taps the hyperlink text.
    };
    privacyText: loginComponentManager.PrivacyText[] = [];
    private static USER_AUTHENTICATION_TAG = 'HUAWEI ID User Authentication Agreement';
  
    build() {
      Column() {
        Row() {
          Text('User Service Agreement and Privacy Statement')
            .id('loginPanel_agreement_dialog_privacy_title')
            .maxFontSize($r('sys.float.ohos_id_text_size_headline8'))
            .minFontSize($r('sys.float.ohos_id_text_size_body1'))
            .fontColor($r('sys.color.ohos_id_color_text_primary'))
            .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
            .fontWeight(FontWeight.Bold)
            .textAlign(TextAlign.Center)
            .textOverflow({ overflow: TextOverflow.Ellipsis })
            .maxLines(2)
        }
        .alignItems(VerticalAlign.Center)
        .constraintSize({ minHeight: 56, maxWidth: 400 })
        .margin({
          left: $r('sys.float.ohos_id_max_padding_start'),
          right: $r('sys.float.ohos_id_max_padding_start')
        })
  
        Row() {
          Text() {
            ForEach(this.privacyText, (item: loginComponentManager.PrivacyText) => {
              if (item?.type === loginComponentManager.TextType.PLAIN_TEXT && item?.text) {
                Span(item?.text)
                  .fontSize($r('sys.float.ohos_id_text_size_body1'))
                  .fontColor($r('sys.color.ohos_id_color_text_primary'))
                  .fontFamily($r('sys.string.ohos_id_text_font_family_regular'))
                  .fontWeight(FontWeight.Regular)
              } else if (item?.type === loginComponentManager.TextType.RICH_TEXT && item?.text) {
                Span(item?.text)
                  .fontSize($r('sys.float.ohos_id_text_size_body1'))
                  .fontColor('#CE0E2D')
                  .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
                  .fontWeight(FontWeight.Medium)
                  .onClick(() => {
                    // The app needs to implement the agreement redirection logic based on item.tag.
                    hilog.info(this.domainId, this.logTag, `click privacy text tag: ${item.tag}`);
                    // HUAWEI ID User Authentication Agreement
                    if (item.tag === AgreementDialog.USER_AUTHENTICATION_TAG) {
                      hilog.info(this.domainId, this.logTag, 'AgreementDialog click.');
                      this.clickHyperlinkText();
                    }
                  })
              }
            }, (item: loginComponentManager.PrivacyText) => item.text.toString())
          }
          .width('100%')
          .textOverflow({ overflow: TextOverflow.Ellipsis })
          .maxLines(10)
          .textAlign(TextAlign.Start)
          .focusable(true)
          .focusOnTouch(true)
          .padding({ left: 24, right: 24 })
        }.width('100%')
  
        Flex({
          direction: FlexDirection.Row
        }) {
          Button('Cancel',
            { type: ButtonType.Capsule, stateEffect: true })
            .id('loginPanel_agreement_cancel_btn')
            .fontColor($r('sys.color.ohos_id_color_text_primary'))
            .fontSize($r('sys.float.ohos_id_text_size_button1'))
            .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
            .backgroundColor(Color.Transparent)
            .fontWeight(FontWeight.Medium)
            .focusable(true)
            .focusOnTouch(true)
            .constraintSize({ minHeight: 40, maxWidth: 400 })
            .width('50%')
            .onClick(() => {
              hilog.info(this.domainId, this.logTag, 'AgreementDialog cancel.');
              this.cancel();
            })
  
          Button('Accept & sign in',
            { type: ButtonType.Capsule, stateEffect: true })
            .id('loginPanel_agreement_dialog_huawei_id_login_btn')
            .fontColor(Color.White)
            .backgroundColor('#CE0E2D')
            .fontSize($r('sys.float.ohos_id_text_size_button1'))
            .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
            .fontWeight(FontWeight.Medium)
            .focusable(true)
            .focusOnTouch(true)
            .constraintSize({ minHeight: 40, maxWidth: 400 })
            .width('50%')
            .onClick(() => {
              hilog.info(this.domainId, this.logTag, 'AgreementDialog confirm.');
              this.confirm();
            })
        }
        .margin({
          top: 8,
          left: $r('sys.float.ohos_id_elements_margin_horizontal_l'),
          right: $r('sys.float.ohos_id_elements_margin_horizontal_l'),
          bottom: 16
        })
      }.backgroundColor($r('sys.color.ohos_id_color_dialog_default_bg'))
      .padding({
        left: 16,
        right: 16
      })
    }
  }
  
  export enum ErrorCode {
    // No HUAWEI ID has been signed in.
    ERROR_CODE_LOGIN_OUT = 1001502001,
    // This HUAWEI ID does not support one-tap sign-in due to some causes. For example, it is not registered in the Chinese mainland.
    ERROR_CODE_NOT_SUPPORTED = 1001500003,
    // Network error.
    ERROR_CODE_NETWORK_ERROR = 1001502005,
    // Internal error.
    ERROR_CODE_INTERNAL_ERROR = 1001502009,
    // Authorization canceled by the user.
    ERROR_CODE_USER_CANCEL = 1001502012,
    // System service exception.
    ERROR_CODE_SYSTEM_SERVICE = 12300001,
    // The user does not accept the agreements.
    ERROR_CODE_AGREEMENT_STATUS_NOT_ACCEPTED = 1005300001,
    // Parameter error.
    ERROR_CODE_PARAMETER_ERROR = 401,
    // Repeated request.
    ERROR_CODE_REQUEST_REFUSE = 1001500002
  }
  ```
  Here is the sample code of the page that shows the HUAWEI ID User Authentication Agreement:
  ```
  import { webview } from '@kit.ArkWeb';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Page for showing the HUAWEI ID User Authentication Agreement.
  @Entry
  @Component
  struct WebPage {
    @State webUrl?: string = '';
    @State progress: number = 0;
    logTag: string = 'WebPage';
    domainId: number = 0x0000;
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Column() {
          Button({ type: ButtonType.Normal }) {
            Image($r('sys.media.ohos_ic_compnent_titlebar_back'))
              .backgroundColor(Color.Transparent)
              .borderRadius(20)
              .width(24)
              .height(24)
              .draggable(false)
              .autoResize(false)
              .focusable(true)
              .fillColor($r('sys.color.ohos_id_color_titlebar_icon'))
              .matchTextDirection(true)
          }
          .alignSelf(ItemAlign.Start)
          .backgroundColor($r('sys.color.ohos_id_color_button_normal'))
          .borderRadius(20)
          .width(40)
          .height(40)
          .onClick(() => {
            this.getUIContext().getRouter().back();
          })
        }
        .height(56)
        .width('100%')
        .justifyContent(FlexAlign.Center)
        .margin({
          top: 36,
          left: 16
        })
  
        Progress({ value: this.progress, type: ProgressType.Linear })
          .width('100%')
          .visibility(this.progress <= 99 ? Visibility.Visible : Visibility.None)
  
        Web({ src: this.webUrl ?? '', controller: this.controller })
          .backgroundColor(Color.Transparent)
          .margin({ bottom: 60 })
          .onProgressChange((event) => {
            hilog.info(this.domainId, this.logTag,
              'onProgressChange: ', (event ? event.newProgress : -1));
            this.progress = event ? event.newProgress : 0;
          })
          .darkMode(WebDarkMode.Auto)
          .forceDarkAccess(true)
          .onLoadIntercept(() => {
            hilog.info(this.domainId, this.logTag, 'onLoadIntercept');
            return false;
          })
          .onErrorReceive((event) => {
            if (event) {
              hilog.error(this.domainId, this.logTag, `onErrorReceive,errorInfo: ${event?.error?.getErrorInfo()}`);
            }
          })
      }
      .alignItems(HorizontalAlign.Start)
      .padding({ left: 12, right: 12, bottom: 60 })
      .width('100%')
      .height('100%')
    }
  
    aboutToAppear(): void {
      hilog.info(0x0000, 'testTag', 'aboutToAppear');
      const params = this.getUIContext().getRouter().getParams() as Record<string, string>;
      this.webUrl = params.url ?? '';
      hilog.info(0x0000, 'testTag', `webUrl: ${this.webUrl}`);
    }
  
    aboutToDisappear(): void {
      hilog.info(0x0000, 'testTag', 'aboutToDisappear');
      if (this.webUrl) {
          try {
              this.controller.stop();
            } catch (error) {
              hilog.error(0x0000, 'testTag',
                `ErrorCode: ${(error as BusinessError).code},  Message: ${(error as BusinessError).message}`);
        }
      }
    }
  }
  ```

#### (Optional) Non-First-Time Sign-in

For subsequent sign-ins, please refer to [the development process for the first sign-in](#first-time-sign-in-1) to import the required modules and obtain an anonymous mobile number. Then, obtain the authorization code from [AuthorizationWithHuaweiIDResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidresponse). For possible exceptions and troubleshooting methods, please refer to Table 1 Errors involved in obtaining an anonymous mobile number.

After successfully obtaining the authorization code, your app should send it to the app server to retrieve the user identifiers (UnionID and OpenID). This allows your app to check whether the user has already been associated with an in-app account.

(1) If so, the app, based on risk assessment, security considerations, and specific business requirements, can display the associated account and allow the user to choose whether to sign in with the HUAWEI ID or proceed with a silent sign-in. If not, app-side development ends.

(2) If not, continue with the development as described in **Step 3** of the [first sign-in process](#first-time-sign-in-1).

#### (Optional) Using DevEco Studio for Easy Development

1. Open the page that requires the one-tap sign-in function and create a container (for example, Column) in build() of the page.
2. On the DevEco Studio menu bar, go to **View** > **Tool Windows** > **Kit Assistant** or press **Alt+K** to open the **Kit Assistant** pane.
3. In the navigation tree on the left, choose **AccountKit** > **QuickLoginButton** and drag it to the newly created container. That is, the code snippet is inserted at the current position.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/E2J2Zl6WQHikbUyN7n6GDg/en-us_image_0000002800270194.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3092C337059A928F3DC9F7F8CEFB66F76D708DA5724A913B235035754FA91597)
  If the code snippet fails to be inserted, locate the fault according to the [instructions](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-kit-assistant).
4. In the getQuickLoginAnonymousPhone function of the automatically generated code snippet, execute the executeRequest function to obtain the response result.
  Check which of the following responses you received and act accordingly based on the descriptions below.
  - The anonymous mobile number and authorization code have been obtained. You can pass the authorization code to the app server to retrieve user identifiers (UnionID and OpenID) and then check whether the user is associated with an in-app account.
    (1) If so, the app, based on risk assessment, security considerations, and specific business requirements, can display the associated account and allow the user to choose whether to sign in with the HUAWEI ID or proceed with a silent sign-in. If not, app-side development ends.
    (2) If not, check whether any of the following exceptions exists. If no exception is found, continue with your development by going to Step 5.
  - Possible exceptions:
    (1) Error code [1001502001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001502001-user-has-not-signed-in-to-huawei-id) is returned, indicating that no HUAWEI ID is signed in.
    (2) Error code [1001500003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001500003-unsupported-scopes-or-permissions) is returned, indicating that the HUAWEI ID user is registered in a region outside of the Chinese mainland.
    (3) The returned anonymous mobile number is empty as the HUAWEI ID has not been bound to the mobile number, the scope or permission has not been applied for, or the scope or permission has not taken effect.
    If any of the above exceptions occurs, your app should show other sign-in options.
5. Implement the sign-in UI of the app and display the HUAWEI ID sign-in button and the HUAWEI ID User Authentication Agreement link. (Implement redirection with a link provided by Account Kit. For details, please refer to point 2 in [Constraints](#constraints).) After the user accepts the agreement and touches the HUAWEI ID sign-in button, an authorization code will be obtained. You can send the code to the app server to obtain user information (the complete mobile number, UnionID, and OpenID).

#### Server-Side Development

1. The app server uses the client ID, client secret, and authorization code to call the [/oauth2/v6/quickLogin/getPhoneNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-quicklogin-by-code#prototype) API for obtaining the complete mobile number and UnionID of a HUAWEI ID user.
2. The app checks whether the user has been associated with its system database based on the obtained complete mobile number or UnionID. If so, bind the obtained UnionID and mobile number to an existing account within the app (skip this step if the user has been bound). If not, create an account and bind the mobile number and UnionID to the account.

#### Development for App-App Server Interaction

#### App-App Server Development

Service process:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/zzg0OOZvTzG3_QzxaJ7B4g/en-us_image_0000002800110262.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=53539F74FA71BC7665ABABCFB461AFF31847F295EC0DCD9A24CFDCE9DF3F93EB)

- Preparations:

1. [Complete the development of the one-tap sign-in function for your app](#app-side-development).
2. Send relevant API requests from your app to your app server [using the fetch method](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-netsend-arkts#sending-a-network-request-using-fetch). Here is the development procedure:
  1. Your app calls the API of the app server to send the authorization code to the app server.
    You need to implement measures to ensure the security of the interaction between the app and the app server.
    ```
    import { rcp } from '@kit.RemoteCommunicationKit';
    import { hilog } from '@kit.PerformanceAnalysisKit';
    import { util } from '@kit.ArkTS';
    import { BusinessError } from '@kit.BasicServicesKit';
    
    // Sample code that demonstrates how the app calls an API.
    export function rcpRequest(authCode: string) {
      // Define the request header.
      const headers: rcp.RequestHeaders = {
        'accept': 'application/json'
      };
      // Define the parameters to be passed.
      const postMessage: Record<string, string> = {
        'authorizationCode': authCode
      };
      const securityConfig: rcp.SecurityConfiguration = {
        tlsOptions: {
          tlsVersion: 'TlsV1.3'
        }
      };
      // Assume that http://localhost:8080 is the app server address.
      const baseUrl = 'http://localhost:8080/login';
      // Define the request object.
      const req = new rcp.Request(baseUrl, 'POST', headers, postMessage);
      try {
        // Create a communication session object.
        const session = rcp.createSession({ requestConfiguration: { security: securityConfig } });
        // Initiate a request.
        session.fetch(req).then((response) => {
          hilog.info(0x0000, 'getRcpResult', 'Succeeded in getting result from server.');
          if (response.body) {
            const decoder = util.TextDecoder.create('utf-8');
            const result = JSON.parse(decoder.decodeToString(new Uint8Array(response.body))) as Record<string, Object>;
            // This is a code example. The actual implementation depends on the data structure returned by the app server.
            const phoneNumber: string = JSON.stringify(result['phone'] ?? '');
            if (phoneNumber) {
              // The app handles the relevant logic.
            }
          } else {
            hilog.error(0x0000, 'getRcpResult', 'Failed to get response body.');
          }
        }).catch((err: BusinessError) => {
          hilog.error(0x0000, 'getRcpResult', `err: err code is ${err.code}, err message is ${JSON.stringify(err)}`);
        });
      } catch (err) {
        hilog.error(0x0000, 'getRcpResult', `err: err code is ${err.code}, err message is ${JSON.stringify(err)}`);
      }
    }
    ```
  2. The app server provides an API for receiving the authorization code obtained by the app.
  3. After obtaining the authorization code, the app server calls the [/oauth2/v6/quickLogin/getPhoneNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-quicklogin-by-code#prototype) API to obtain the complete mobile number, UnionID, and OpenID from the Account Kit server. For details, see [Server-Side Development](#server-side-development).
  4. Based on the obtained UnionID, OpenID, and complete mobile number, the app server checks whether the signing-in user is a new user and whether the user has been associated with an account within the app. (Develop this check mechanism based on your actual service needs.)
  5. User information is saved to or updated on the app server. After necessary processing is complete, the app server returns the user information to the app.

#### Joint Commissioning Between the App and App Server

Prerequisites: You have completed necessary development work on the app and app server based on the sign-in scheme that you adopt. For details, please refer to [App-Side Development](#app-side-development), [Server-Side Development](#server-side-development), and [App-App Server Development](#app-app-server-development).

1. After obtaining the authorization code, the app sends it to the app server through the relevant API. The app server uses the authorization code to obtain the user's UnionID, OpenID, and the mobile number associated with their HUAWEI ID.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/UMCyySI5QuqIX7fvIK3nTQ/en-us_image_0000002828550157.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0F686D8AA45D3BAECB8C4E1E11A09762DDACB73D28D15C20D4703E79965200E)
2. After successful sign-in via the mobile number, UnionID, or OpenID (according to relevant sign-in schemes) bound to a HUAWEI ID, the app server will return the user information to the app. The app can choose whether to persistently store the user information locally as needed, such as the sign-in status, account name, mobile number, and user ID.
3. The user information is displayed on the home screen or personal information screen, as shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/a4pQNMGJQWWSMgBTfGzZwA/en-us_image_0000002828670085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=80864BD84027544094D5918D0D7C4C98AFDE9ECAA3AE274D5AF98394A706211B)

#### Verification After Development

#### Suggestions on User Experience Guarantee Within an App That Has Integrated the One-Tap HUAWEI ID Sign-In Function

After the development is complete, check whether your app delivers a user experience that meets the expectation after the one-tap HUAWEI ID sign-in function is integrated based on the following criteria:

| No. | Criterion | Type | Description |
| --- | --- | --- | --- |
| 1 | HUAWEI ID sign-in design guidelines | Rule | Your app should meet the rules specified in **[HUAWEI ID Instant Login Button](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344#section41792374210)** under [HUAWEI ID Web Login Function](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344) to create an easy-to-use, efficient, consistent, and secure sign-in experience. |
| 2 | Service security verification principles | Suggestion | After obtaining the user's phone number with the user's consent, the app must perform necessary security verification based on its own service risk control system to ensure the security of user data. |
| 3 | User interaction experience principles | Suggestion | (1) The user agreement, privacy agreement, and HUAWEI ID user authentication agreement are provided on the sign-in screen and can be tapped to view their details. (2) When a user finishes viewing the details of an agreement and chooses to exit the agreement details screen, the app should show the screen that the user is viewing before going to the agreement details screen. (3) The user can sign in only after accepting all the agreements. If the user directly taps the button for signing in via HUAWEI ID without accepting all the agreements, a clear reminder must be displayed to tell the user that they need to accept all the agreements first. (4) After a tap on the sign-in button, the sign-in process will be complete as expected, and the avatar and nickname authorization screen can be displayed. Even a cancel operation is performed on the authorization screen, the user still successfully signs in. If an exception occurs, the relevant screen must be terminated in a timely manner, preventing the app from crashing. |
| 4 | User experience principles for content on the sign-in screen | Suggestion | (1) If no other sign-in methods are provided, the entry to other sign-in methods should not be displayed. (2) After a user signs in through the one-tap HUAWEI ID sign-in function, the anonymous mobile number displayed must be that obtained from HUAWEI ID, instead of any other sources. (3) The agreements that are displayed to users must contain the [HUAWEI ID User Authentication Agreement](https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US), and must be clickable and loadable. When a user finishes viewing the details of an agreement and chooses to exit the agreement details screen, the app should show the screen that the user is viewing before going to the agreement details screen. |
| 5 | User experience principles for exception handling | Suggestion | When troubleshooting, note that: (1) Upon a sign-in exception (for example, the network is abnormal or the HUAWEI ID outside the Chinese mainland is used), do not transparently transmit the original information such as the error code to the user. (2) If SMS verification is triggered during sign-in, after the verification is successful, the app should not display any other verification code input screen. |
| 6 | User experience principles related to app lifecycle changes | Suggestion | The user sign-in status must remain unchangeable before and after the app update. |
