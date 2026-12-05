---
title: "ArkTS Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit
fileName: errorcode-account-kit
lang: en
section: "Guides and API references > API references > Application Services > Account Kit"
updated: "2026-12-02 11:54:47"
---
# ArkTS Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1001500001 App Certificate Fingerprint Verification Failure

**Message**

Failed to check the fingerprint of the app bundle.

**Description**

The certificate fingerprint of the app fails to be verified.

**Possible causes**

For details, please refer to [1001500001 Fingerprint Certificate Verification Failure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1).

**Solution**

For details, please refer to [1001500001 Fingerprint Certificate Verification Failure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1).

#### 1001500002 Repeated Request

**Message**

This error code is reported when a request is already being processed.

**Description**

Repeated request.

**Possible causes**

The user requests a page of Account Kit repeatedly.

**Solution**

No special processing is required.

#### 1001500003 Unsupported Scopes or Permissions

**Message**

The scopes or permissions are not supported.

**Description**

The scopes or permissions are not supported.

**Possible causes**

1. The signed-in HUAWEI ID does not support the data requested by the authorized app.
2. In scenarios such as real-name information retrieval/verification and face-based identity verification, a user signs in with a HUAWEI ID registered in the Chinese mainland but uses a Hong Kong, Macao, and Taiwan Travel Permit for identity verification.
3. In scenarios such as real-name information verification and face-based identity verification, PCs/2-in-1 devices or devices without a functioning front camera do not support authorization based on the passed **verifyRealName** and **verifyFace** scopes.
4. During the atomic service development, the **profile** scope is passed when [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) is called and **supportAtomicService** is not set to **true**.
5. During atomic service development, the **phone** scope is passed when the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) API is called.
6. In scenarios such as real-name information verification and face-based identity verification, the HUAWEI ID used for sign-in is a child account.
7. The app on a wearable, TV, or car requests scopes that are not supported.
8. In the one-tap sign-in scenario, the HUAWEI ID used is not registered in the Chinese mainland.

**Solution**

1. Guide the user to switch to a HUAWEI ID registered in the Chinese mainland or register a new one for re-authentication. In the one-tap sign-in scenario, display alternative sign-in methods in your app.
2. In scenarios such as real-name information retrieval/verification and face-based identity verification, guide the user to switch to a HUAWEI ID that has completed identity verification with a Chinese mainland ID card.
3. In scenarios such as real-name information verification and face-based identity verification, use another device with a functioning front camera to authorize the **verifyRealName** and **verifyFace** scopes.
4. During the atomic service development, pass the **profile** scope when calling [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) and set **supportAtomicService** to **true**.
5. The atomic service cannot directly call this API to obtain the mobile number. Refer to [Mobile Number Quick Verification Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-getphonenumber) to obtain the mobile number.
6. Guide the user to switch to an adult HUAWEI ID registered in the Chinese mainland or register a new one, and then re-trigger the API.
7. Guide the user to use another device that supports the API.
8. Show other ways to sign in.

#### 1001500004 Function Not Supported by the Signed-In HUAWEI ID

**Message**

The account does not support this function.

**Description**

This function is unavailable for the HUAWEI ID already signed in.

**Possible causes**

1. The signed-in HUAWEI ID is not registered in the Chinese mainland. As a result, the API for obtaining the mobile number consistency status cannot be called.
2. The one-tap HUAWEI ID sign-in API is not supported on TVs and cars if a child account is used.

**Solution**

1. Guide the user to switch to a HUAWEI ID registered in the Chinese mainland or register a new one, and then re-trigger the API.
2. Call the one-tap HUAWEI ID sign-in API using an adult account on TVs and cars.

#### 1001500005 Function Restricted

**Message**

This function is restricted from being called.

**Description**

This function is restricted.

**Possible causes**

The [getMobileNumberConsistency](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#getmobilenumberconsistency) API for obtaining the mobile number consistency status has been called for more than 50 times within 24 hours.

**Solution**

1. The app limits calls to the API for obtaining the mobile number consistency status to a maximum of 50 within a 24-hour period.
2. If this error code is displayed during debugging, restart your device to rectify the error.

#### 1001502001 User Has Not Signed In to HUAWEI ID

**Message**

The user has not logged in with HUAWEI ID.

**Description**

The user has not signed in with their HUAWEI ID.

**Possible causes**

The user has not signed in with their HUAWEI ID.

**Solution**

Call [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) and set **forceLogin** to **true** to open the sign-in screen or guide the user to sign in with a HUAWEI ID in system settings.

#### 1001502002 App Not Authorized

**Message**

The application is not authorized.

**Description**

The app is not authorized.

**Possible causes**

1. When the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) API is called and **forceAuthorization** is set to **false**, the user has not granted authorization to the app.
2. **idValue** is not correctly passed according to [ConsistencyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#consistencyrequest) in [getMobileNumberConsistency](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#getmobilenumberconsistency), or the user has revoked authorization for the app.
3. **idValue** is not correctly passed according to [StateRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#staterequest) in [getHuaweiIDState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#gethuaweiidstate), or the user has revoked authorization for the app.

**Solution**

1. To guide the user to authorize the app, call [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) and set **forceAuthorization** to **true** (default value) to open the authorization screen for the user.
2. Obtain **idValue** correctly by referring to [ConsistencyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#consistencyrequest), or authorize the app again.
3. Obtain **idValue** correctly by referring to [StateRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#staterequest), or authorize the app again.

#### 1001502003 Invalid Input Parameter Value

**Message**

Invalid input parameter value.

**Description**

The input parameter value is invalid.

**Possible causes**

1. **client_id** is not configured or is configured incorrectly.
2. The profile file is invalid.
3. In one-tap sign-in scenarios, the passed anonymous mobile number is incorrect or the authorization API [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) is not called to obtain the anonymous mobile number.
4. Incorrect parameters are passed to the API. For example, neither **scopes** nor **permissions** is passed when the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) API is called.

**Solution**

1. Sign in to AppGallery Connect, go to [Development and services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myProject), select the desired project and app, and find the client ID and app ID of the app in the **App information** area on the **General information** tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/xDYVqTF5RHOcMgpL9mGY6w/en-us_image_0000002800110258.png?HW-CC-KV=V1&HW-CC-Date=20261205T130633Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C158D79CD24D4ECDEE756776303B04F08F1F965E436A29D8AC36B894CD28485)
  - If the client ID and app ID are different, check whether **client_id** in the **module.json5** file of the module whose **module type** is **entry** is configured or whether its value is correct. For details, please refer to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
  - If the client ID and app ID are the same, the client ID can be not configured.
2. Request a new profile in AppGallery Connect and sign your app again. In the debugging phase, request a profile and manually sign the profile by referring to [Requesting a Debug Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278). In the release phase, request a profile and manually sign the profile by referring to [Requesting a Release Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090).
3. Obtain the anonymous mobile number through the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) API and use it as a parameter to call the one-tap sign-in API.
4. Check API parameters related to [authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication).

#### 1001502005 Network Error

**Message**

Network error.

**Description**

A network error occurs.

**Possible causes**

The device is not connected to the network.

**Solution**

Check the network connection.

#### 1001502009 Internal Error

**Message**

Internal error.

**Description**

An internal error occurred.

**Possible causes**

Internal errors, such as Account Kit server errors.

**Solution**

1. Restart the device and try again.
2. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354306240980&keyWord=Account Kit). Huawei will get back to you as soon as possible.

#### 1001502012 Authorization Revoked

**Message**

The user canceled the authorization.

**Description**

The user revokes authorization.

**Possible causes**

The user revokes authorization.

**Solution**

No special handling is required because the user revokes authorization.

#### 1001502014 Required Scopes or Permissions Not Requested

**Message**

The app does not have the required scopes or permissions.

**Description**

The app does not have the required scopes or permissions.

**Possible causes**

For details, please refer to [1001502014 Necessary Scopes Not Requested](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2).

**Solution**

For details, please refer to [1001502014 Necessary Scopes Not Requested](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2).

#### 1001600001 Network Unavailable

**Message**

The network is unavailable.

**Description**

The network is unavailable.

**Possible causes**

The network is not properly connected.

**Solution**

Ensure that the network is properly connected.

#### 1001600002 Account Not Signed In

**Message**

The user has not logged in with HUAWEI ID.

**Description**

The user has not signed in with their HUAWEI ID.

**Possible causes**

The user has not signed in with their HUAWEI ID.

**Solution**

To guide the user to sign in, call [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) and set **forceLogin** to **true** to open the sign-in screen or guide the user to sign in with a HUAWEI ID in system settings.

#### 1001600003 App Certificate Fingerprint Verification Failure

**Message**

Failed to check the fingerprint of the application bundle.

**Description**

The certificate fingerprint of the app fails to be verified.

**Possible causes**

1. **client_id** has an incorrect value. (For example, it is set to the project's client ID.)
2. The certificate fingerprint of the app is not configured or incorrectly configured.

**Solution**

1. Make sure that the client ID in the **module.json5** file of the module whose **module type** is **entry** is correctly set by referring to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
2. Check the certificate fingerprint of the app in AppGallery Connect. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570).

#### 1001600004 Required Permissions Not Requested

**Message**

The application does not have the required permissions.

**Description**

The app does not have the required permissions.

**Possible causes**

The permissions of the corresponding API are not requested.

**Solution**

Request the required permissions.

#### 1001600005 Operation Canceled by User

**Message**

The user canceled the current operation.

**Description**

The user canceled the current operation.

**Possible causes**

The user canceled the current operation.

**Solution**

No special processing is required.

#### 1001600006 Verification Factor Unavailable

**Message**

The requested verification factors are unavailable on the device.

**Description**

The verification factor is not supported on the device.

**Possible causes**

Verification factors, such as the mobile number, security mobile number, email address, and security email address, are not configured for secondary verification.

**Solution**

Guide the user to go to **Personal info** or **Account security** under **Settings** > **HUAWEI ID** to configure verification factors.

#### 1001600007 Internal Error

**Message**

Internal error.

**Description**

An internal error occurred.

**Possible causes**

Internal errors, such as Account Kit server errors.

**Solution**

1. Restart the device and try again.
2. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354306240980&keyWord=Account Kit). Huawei will get back to you as soon as possible.

#### 1001600011 API Not Supported on the Device

**Message**

This device does not support this API.

**Description**

The device does not support this API.

**Possible causes**

The device supports the SysCap associated with the API but does not support the API itself.

**Solution**

Avoid using this API on the device. Alternatively, implement conditional checks in your code to mitigate the impacts arising from the app running on different devices, particularly under abnormal circumstances.

#### 1008100001 Internal Error

**Message**

Internal error.

**Description**

An internal error occurred.

**Possible causes**

Internal errors, such as Account Kit server errors.

**Solution**

1. Restart the device and try again.
2. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354306240980&keyWord=Account Kit). Huawei will get back to you as soon as possible.

#### 1008100002 Network Unavailable

**Message**

The network is unavailable.

**Description**

The network is unavailable.

**Possible causes**

The network is not properly connected.

**Solution**

Ensure that the network is properly connected.

#### 1008100003 Account Not Signed In

**Message**

The user has not signed in with HUAWEI ID.

**Description**

The user has not signed in with their HUAWEI ID.

**Possible causes**

The user has not signed in with their HUAWEI ID.

**Solution**

To guide the user to sign in, call [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) and set **forceLogin** to **true** to open the sign-in screen or guide the user to sign in with a HUAWEI ID in system settings.

#### 1008100004 App Certificate Fingerprint Verification Failure

**Message**

Failed to check the fingerprint of the app bundle.

**Description**

The certificate fingerprint of the app fails to be verified.

**Possible causes**

1. **client_id** has an incorrect value. (For example, it is set to the project's client ID.)
2. The certificate fingerprint of the app is not configured or incorrectly configured.

**Solution**

1. Make sure that the client ID in the **module.json5** file of the module whose **module type** is **entry** is correctly set by referring to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
2. Check the certificate fingerprint of the app in AppGallery Connect. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570).

#### 1008100005 Required Permissions Not Requested

**Message**

The app does not have the required permissions.

**Description**

The app does not have the required permissions.

**Possible causes**

The permissions of the corresponding API are not requested.

**Solution**

Check whether the permissions of the corresponding API have been requested. For details about how to request the permissions, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-choose-address-dev#prerequisites).

#### 1008100006 User Exits Shipping Address Management Service Without Completing Current Operation

**Message**

The user quits the shipping address management service without finishing.

**Description**

The user exits the shipping address management service without completing the current operation.

**Possible causes**

The user cancels the operation or closes the shipping address management screen without completing the shipping address selection.

**Solution**

No special processing is required.

#### 1008100007 Shipping Address Management Service Unavailable for Current HUAWEI ID

**Message**

The shipping address management service does not support the HUAWEI ID that is already signed in.

**Description**

The shipping address management service is unavailable for the HUAWEI ID signed in.

**Possible causes**

The shipping address management service is unavailable for the HUAWEI ID signed in, for example, a HUAWEI ID registered outside the Chinese mainland.

**Solution**

Guide the user to switch to a HUAWEI ID registered in the Chinese mainland or register a new one, or use other methods to obtain the shipping address.

#### 1010060001 User Canceled Invoice Service

**Message**

The operation was canceled by the user.

**Description**

The user cancels the invoice service.

**Possible causes**

The user cancels the operation before it is complete.

**Solution**

No special processing is required.

#### 1010060002 Internal System Error

**Message**

System internal error.

**Description**

Internal system error.

**Possible causes**

Internal errors, such as Account Kit server errors.

**Solution**

1. Restart the device and try again.
2. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354306240980&keyWord=Account Kit). Huawei will get back to you as soon as possible.

#### 1010060003 App Certificate Fingerprint Verification Failure

**Message**

Failed to check the fingerprint of the app bundle.

**Description**

The certificate fingerprint of the app fails to be verified.

**Possible causes**

1. **client_id** has an incorrect value. (For example, it is set to the project's client ID.)
2. The certificate fingerprint of the app is not configured or incorrectly configured.

**Solution**

1. Make sure that the client ID in the **module.json5** file of the module whose **module type** is **entry** is correctly set by referring to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
2. Check the certificate fingerprint of the app in AppGallery Connect. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570).

#### 1010060004 Calls Too Frequent

**Message**

Too frequent API calls.

**Description**

The API is called too frequently.

**Possible causes**

The API call interval is too short.

**Solution**

Control the API call frequency.

#### 1010060005 Network Connection Error

**Message**

Network connection error.

**Description**

Network connection error.

**Possible causes**

The network is not properly connected.

**Solution**

Ensure that the network is properly connected.

#### 1010060006 Account Not Signed In

**Message**

The HUAWEI ID is not signed in.

**Description**

The user has not signed in with their HUAWEI ID.

**Possible causes**

The user has not signed in with their HUAWEI ID.

**Solution**

To guide the user to sign in, call [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) and set **forceLogin** to **true** to open the sign-in screen or guide the user to sign in with a HUAWEI ID in system settings.

#### 1010060007 Invoice Title Already Exists

**Message**

Failed to create an invoice title because the title already exists.

**Description**

Failed to create the invoice title because it already exists.

**Possible causes**

The invoice title already exists.

**Solution**

No special processing is required.

#### 1010060008 Invoice Service Unavailable for Current HUAWEI ID

**Message**

The invoice service does not support the logged HUAWEI ID.

**Description**

The invoice service is unavailable for the HUAWEI ID signed in.

**Possible causes**

The HUAWEI ID may be registered outside the Chinese mainland.

**Solution**

Guide the user to switch to a HUAWEI ID registered in the Chinese mainland or register a new one, or use other methods to obtain the invoice title.

#### 1005300001 User Does Not Accept Agreements

**Message**

The user did not accept the agreement.

**Description**

The user does not accept the agreement.

**Possible causes**

When the HUAWEI ID sign-in component is used, the agreement status is not set to **ACCEPTED**.

**Solution**

The user needs to manually accept the agreements.

#### 1005300002 One-Tap HUAWEI ID Sign-in Button Not Tapped by User

**Message**

The user did not click the HUAWEI ID login button.

**Description**

The user does not tap the one-tap HUAWEI ID sign-in button.

**Possible causes**

You directly call the **continueLogin** API before the one-tap HUAWEI ID sign-in button is tapped.

**Solution**

Call the **continueLogin** API only when the user taps the one-tap HUAWEI ID sign-in button and taps the button for accepting agreements and signing in from the displayed dialog box.

#### 1009900002 Youth Mode Not Enabled

**Message**

The minors mode is not enabled.

**Description**

The youth mode is not enabled.

**Possible causes**

The password verification request is called when the youth mode is not enabled.

**Solution**

[Enable the youth mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-app-turn-on-minorsprotection).

#### 1009900003 Operation Canceled by User

**Message**

The user canceled the operation.

**Description**

The user canceled the operation.

**Possible causes**

A user taps a screen close button.

**Solution**

Implement the logic for cases where the user cancels the current operation.

#### 1009900005 Youth Mode Already Enabled

**Message**

The minors mode is already on.

**Description**

The youth mode is already enabled.

**Possible causes**

The youth mode enabling API is repeatedly called when the youth mode has been enabled.

**Solution**

Call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)() or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)() to check the status of the youth mode. If the youth mode is disabled, call the API to enable it.

#### 1009900006 Youth Mode Already Disabled

**Message**

The minors mode is already off.

**Description**

The youth mode is already disabled.

**Possible causes**

The youth mode disabling API is repeatedly called when the youth mode has been disabled.

**Solution**

Call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)() or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)() to check the status of the youth mode. If the youth mode is enabled, call the API to disable it. Otherwise, do not call this API repeatedly.

#### 1009900007 Unsupported Account

**Message**

Unsupported HUAWEI ID.

**Description**

The account is not supported.

**Possible causes**

The HUAWEI ID may be registered outside the Chinese mainland.

**Solution**

Guide the user to sign in with a HUAWEI ID registered in the Chinese mainland.

#### 1009900011 Service Unavailable

**Message**

Service not available.

**Description**

Service unavailable.

**Possible causes**

PrivateSpace is active on the device.

**Solution**

Prompt the user to disable PrivateSpace by going to **Settings** > **Privacy** > **PrivateSpace**, or build your own youth mode as needed.

#### 1002500001 Network Unavailable

**Message**

The network is unavailable.

**Description**

The network is unavailable.

**Possible causes**

The network is not properly connected.

**Solution**

Ensure that the network is properly connected.

#### 1002500002 Account Not Signed In

**Message**

The user has not logged in with HUAWEI ID.

**Description**

The user has not signed in with their HUAWEI ID.

**Possible causes**

The user has not signed in with their HUAWEI ID.

**Solution**

To guide the user to sign in, call [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) and set **forceLogin** to **true** to open the sign-in screen or guide the user to sign in with a HUAWEI ID in system settings.

#### 1002500003 App Certificate Fingerprint Verification Failure

**Message**

Failed to check the fingerprint of the application bundle.

**Description**

The certificate fingerprint of the app fails to be verified.

**Possible causes**

1. **client_id** has an incorrect value. (For example, it is set to the project's client ID.)
2. The certificate fingerprint of the app is not configured or incorrectly configured.

**Solution**

1. Make sure that the client ID in the **module.json5** file of the module whose **module type** is **entry** is correctly set by referring to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
2. Check the certificate fingerprint of the app in AppGallery Connect. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570).

#### 1002500004 Required Permissions Not Requested

**Message**

The application does not have the required permissions.

**Description**

The app does not have the required permissions.

**Possible causes**

The permissions of the corresponding API are not requested.

**Solution**

Check whether the permissions of the corresponding API have been requested. For details about how to request the permissions, please refer to the development prerequisites in the corresponding scenario.

#### 1002500005 Verification Canceled by User

**Message**

The user canceled the verification of the HUAWEI ID.

**Description**

The user canceled the verification operation.

**Possible causes**

The user canceled the verification operation.

**Solution**

No special processing is required.

#### 1002500006 Internal Error

**Message**

Internal error.

**Description**

An internal error occurred.

**Possible causes**

An error occurs on the Account Kit server, an API that is not supported by the current device is called, or other internal errors occur.

**Solution**

1. Restart the device and try again.
2. Check whether the current device supports the API. You are advised to use [canIUse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#using-caniuse-to-determine-whether-a-syscap-can-be-called) to check whether the current device supports the API before calling the API.
3. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354306240980&keyWord=Account Kit). Huawei will get back to you as soon as possible.

#### 1002500008 Identity Verification Not Supported for Current HUAWEI ID

**Message**

Real-name verification is not supported for the HUAWEI ID.

**Description**

The HUAWEI ID does not support identity verification.

**Possible causes**

The HUAWEI ID used is not registered in the Chinese mainland.

**Solution**

Guide the user to sign in with a HUAWEI ID registered in the Chinese mainland and try again.

#### 1002500009 Identity Verification Channel Validation Failed

**Message**

Real-name channel verification failed.

**Description**

Failed to validate the identity verification channel.

**Possible causes**

1. The identity verification channel ID passed is incorrect.
2. An error occurred during identity verification channel validation.

**Solution**

1. Ensure that the identity verification channel ID is correct.
2. [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354306240980&keyWord=Account Kit). Huawei will get back to you as soon as possible.

#### 1002500011 Unmatched Face in Proof of Identity

**Message**

Your face does not match your facial image as proof of identity.

**Description**

The user's face does not match the facial image used as proof of identity.

**Possible causes**

The user's face does not match the facial image used as proof of identity.

**Solution**

Instruct the user to perform facial verification again.

#### 1002500012 No Real-Name Information Found

**Message**

No real-name information is found for the HUAWEI ID.

**Description**

No real-name information is found.

**Possible causes**

The account is not verified by real-name information.

**Solution**

Instruct the user to go to the **Real-name authentication** menu under **Settings** > **HUAWEI ID** > **Personal info** to complete identity verification.

#### 1002500013 Unmatched Name and ID Card Number

**Message**

Your name and ID number do not match.

**Description**

The name does not match the ID card number.

**Possible causes**

1. The user input is incorrect.
2. The user may have changed the household register recently, or reported the loss of the ID card and obtained a new card. However, the new identity information has not been synchronized with that of the Ministry of Public Security.

**Solution**

1. Enter the name and ID card number again and try again.
2. If the error is caused by cause 2, try again later.

#### 1002500014 Too Many Attempts for Identity Verification

**Message**

Too many real-name verification attempts.

**Description**

Too many identity verification attempts.

**Possible causes**

Too many identity verification attempts.

**Solution**

Try again 24 hours later.

#### 1002500015 Invalid Parameter verificationToken

**Message**

The verificationToken parameter is incorrectly set.

**Description**

The **verificationToken** parameter is invalid.

**Possible causes**

The **verificationToken** parameter is invalid.

**Solution**

Obtain the correct value of **verificationToken** and try again.

#### 1002500016 API Not Supported on Device

**Message**

This device does not support this API.

**Description**

The device does not support this API.

**Possible causes**

The device's front camera is unavailable in the scenario of verifying the identity by face.

**Solution**

Rectify the front camera fault or replace the device with one that has a functioning front camera, and try again.

#### 1026900001 User Has Not Signed in to HUAWEI ID

**Message**

The user has not logged in with HUAWEI ID.

**Description**

The user has not signed in with their HUAWEI ID.

**Possible causes**

The user has not signed in with their HUAWEI ID.

**Solution**

To guide the user to sign in, call [LoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#loginwithhuaweiidrequest) and set **forceLogin** to **true** to open the sign-in screen or guide the user to sign in with a HUAWEI ID in system settings.

#### 1026900003 Internal Error

**Message**

Internal error, possibly an IPC failure.

**Description**

An internal error occurred.

**Possible causes**

An internal error occurred in the system.

**Solution**

1. Restart the device and try again.
2. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1026900004 Server Error

**Message**

Server error.

**Description**

Server error.

**Possible causes**

An Account Kit server error occurred.

**Solution**

1. Restart the device and try again.
2. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1026900005 Network Error

**Message**

Network error.

**Description**

A network error occurs.

**Possible causes**

The device is not connected to the Internet.

**Solution**

Check the network connection.

#### 1026900006 Parameter Error

**Message**

Parameter check failed.

**Description**

Parameter error.

**Possible causes**

The type or value of the input parameter is invalid.

**Solution**

Verify that the type and value of the input parameter are valid, and then try again.

#### 1026900007 Unavailable in the Country or Region

**Message**

Unsupported country/region.

**Description**

The service is unavailable in the country or region.

**Possible causes**

The service is unavailable in the country or region where the user is located.

**Solution**

Guide the user to switch to a HUAWEI ID registered in the Chinese mainland or register a new one.

#### 1026900008 Operation Canceled by User

**Message**

The user canceled the current operation.

**Description**

The user canceled the current operation.

**Possible causes**

The user canceled the operation.

**Solution**

No special handling is required because the user canceled the operation.

#### 1026900009 Permissions Unavailable for the App

**Message**

The app does not have the required permissions.

**Description**

The app does not have the required permissions.

**Possible causes**

The app does not have the required permissions.

**Solution**

Apply for the permission to obtain the friend and family member list supported by the My circle feature on the HUAWEI Developers website.
