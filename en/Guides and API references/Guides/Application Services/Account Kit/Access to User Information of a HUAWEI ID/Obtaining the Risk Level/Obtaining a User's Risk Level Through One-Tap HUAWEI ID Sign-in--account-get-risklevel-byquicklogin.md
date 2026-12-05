---
title: "Obtaining a User's Risk Level Through One-Tap HUAWEI ID Sign-in"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-byquicklogin
fileName: account-get-risklevel-byquicklogin
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID > Obtaining the Risk Level"
updated: "2026-12-02 11:49:28"
---
# Obtaining a User's Risk Level Through One-Tap HUAWEI ID Sign-in

#### Use Cases

In sign-in risk control scenarios, the app can use [one-tap HUAWEI ID sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login) to obtain a user's risk level, enabling risk management for malicious accounts and enhancing the app's overall security.

#### Constraints

The capability of obtaining a user's risk level through one-tap HUAWEI ID sign-in is supported on phones, tablets, and PCs/2-in-1 devices. Starting from version 5.1.1(19), it is also supported on TVs.

#### Service Process

**Figure 1** Process of obtaining the risk level of a HUAWEI ID through one-tap HUAWEI ID sign-in (first-time sign-in)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/v1m5C_ZkRZ2qLERcSbvqWg/en-us_image_0000002800270204.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5941FB8AB88B48614806CF62E9E85B1277C9F8AFE8D410596E6C5C398C807DCE)

1. Ensure that the device account (HUAWEI ID) has already signed in, the anonymous mobile number has been obtained, and the user signs in to the app using a HUAWEI ID for the first time. For details, please refer to [Service Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#service-process). (If it is not the first time for the user to sign in using a HUAWEI ID, the risk level of the HUAWEI ID can be obtained through the method described in [Obtaining a User's Risk Level Through Other Ways for HUAWEI ID Sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-on-demand-acquisition).)
2. Call the [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) component and set the **riskLevel** field in [LoginWithHuaweiIDButtonParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttonparams) to display the app sign-in screen.
3. After the user accepts the agreement and taps the one-tap HUAWEI ID sign-in button, the app will obtain data such as the authorization code from [HuaweiIDCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#huaweiidcredential).
4. Pass the obtained authorization code to the app server. The app server calls the API for [Obtaining the Risk Level](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel) to query the risk level of the signing-in HUAWEI ID.
5. The app determines whether to continue with the sign-in process or return the corresponding risk control measure based on the risk level.

#### API Description

For details about the one-tap HUAWEI ID sign-in API, please refer to [API Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#api-description). When your app needs to obtain a user's risk level, you need to pass the **riskLevel** field to [LoginWithHuaweiIDButtonParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttonparams) of the [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) component, and query the user's risk level based on the authorization code returned by the API.

| API | Description |
| --- | --- |
| [LoginWithHuaweiIDButtonParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginwithhuaweiidbuttonparams) | [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) component parameters. You can determine whether to pass the **riskLevel** field to query users' risk levels as needed. |

#### Prerequisites

1. [Make required preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#prerequisites) for the development of one-tap HUAWEI ID sign-in.
2. Request the required scope before using the capability for obtaining a user's risk level.
  If the scope request is incomplete or rejected, error [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2) will be reported. Request the scope via [accountkit@huawei.com](mailto:accountkit@huawei.com).
  We will respond within 1–2 working days, so please check your email for updates. Provide necessary information based on the email template.
  **Subject**: Request the Scope for Obtaining the Risk Level
  **Body**: Describe the scope you want to request.
  **Company name**: xxx
  **App name:** xxx
  **App package name:** com.xxx.xxx
  **App ID**: 1xxxx12
  **Client ID**: 1xxxx14
  **Background**: Provide a brief introduction to your app
  **Application scenario**: Describe the scenario by text, flowchart, or video. If needed, you can use the scenarios of similar apps for clearer description.
  **Necessity of the scope**: Please provide the necessity of the scope and information required by the app.

#### App–Side Development

1. Implement the capabilities of obtaining the device's HUAWEI ID status and obtaining the HUAWEI ID-associated anonymous mobile number by referring to the relevant parts in the [development process of one-tap sign-in via HUAWEI ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#first-time-sign-in-1). Before moving on to the next step, make sure that a HUAWEI ID has signed in on the device, the HUAWEI ID-associated anonymous mobile number has been obtained, and this is the first time the HUAWEI ID is used to sign in to the app.
2. Refer to the sample code for showing the one-tap sign-in screen and obtaining an authorization code in the [development process of one-tap sign-in via HUAWEI ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#first-time-sign-in-1). In the sample code, set **riskLevel** to **true** in **params** of the [LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) component, and keep the rest parts unchanged to show the app's sign-in screen.
  ```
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
      supportDarkMode: true,
      // verifyPhoneNumber: indicates whether to display the SMS verification code screen provided by Account Kit if a HUAWEI ID user did not perform SMS verification in the past 90 days.
      verifyPhoneNumber: true,
      // riskLevel: indicates whether the app obtains the risk level of a HUAWEI ID after the HUAWEI ID is signed in.
      riskLevel: true,
    },
    controller: this.controller
  })
  ```
3. After the user accepts the agreements and taps the one-tap sign-in button, the authorization code can be obtained. By passing the authorization code to the app server, the app can obtain the user's risk level.

#### Server-Side Development

1. The app server calls the [API for obtaining user-level credentials](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token#prototype) with the client ID, client secret, and authorization code to request an access token and a refresh token from the Account Kit server.
2. The app server uses the access token to call the API for [obtaining a user's risk level](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel#prototype).
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your app does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, due to password change, HUAWEI ID sign-out, or device removal from the list of devices with the HUAWEI ID already signed in), the app can call the authorization API again for requesting user authorization to obtain an authorization code and use it to obtain a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the app server needs to notify the app to call the authorization API again to request user authorization.
3. Based on the obtained user's risk level, the app server determines whether to perform additional verification on the user or block the user behavior.
