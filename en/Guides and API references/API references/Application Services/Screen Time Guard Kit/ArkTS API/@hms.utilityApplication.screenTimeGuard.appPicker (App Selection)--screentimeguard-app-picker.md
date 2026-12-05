---
title: "@hms.utilityApplication.screenTimeGuard.appPicker (App Selection)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-app-picker
fileName: screentimeguard-app-picker
lang: en
section: "Guides and API references > API references > Application Services > Screen Time Guard Kit > ArkTS API"
updated: "2026-12-02 11:54:58"
---
# @hms.utilityApplication.screenTimeGuard.appPicker (App Selection)

#### Module Overview

The list of installed apps is considered sensitive user privacy. If a screen time guard app obtains related data, it may use the data to construct user profiles, leading to privacy leaks. To mitigate this risk, Screen Time Guard Kit provides the screen time guard app with anonymized app tokens to use in place of specific app details.

The app selection module provides the capability of conversion between tokens and specific app information for the screen time guard app while ensuring user privacy protection. This module displays specific app information through a semi-modal page, and the screen time guard app can only interact with the page through tokens.

Currently, the app selection module can launch two types of pages:

- App selection page: used to convert a specific app into a token. The page displays the installed apps in the system and provides the selection function. After an operation is complete, the token corresponding to the selected app is returned.
- Permitted app redirect page: used to convert a token into a specific app and provides the redirect function. The page converts the input token into the corresponding app icon and name and displays them. Users can tap the icon on the page to start and redirect to the app.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { appPicker } from '@kit.ScreenTimeGuardKit';
```

#### startAppPicker

startAppPicker(context: common.Context, appSelection: guardService.AppInfo): Promise<string[]>

Displays the app selection semi-modal page, listing apps installed on the device for user selection. This API returns an array of tokens representing the user's selected apps once the operations is complete. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | App context (only [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) is supported). |
| appSelection | [guardService.AppInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#appinfo) | Yes | Selected apps. After calling this API, the system will pre-select the corresponding apps on the launched app selection page based on the token list specified in this parameter. **Note:** If the token array contains invalid tokens (only tokens obtained via the [startAppPicker](#startapppicker) API by the same screen time guard app on the same device are considered valid), the system will automatically filter them out and apply the pre-selection only to the valid ones. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<string[]> | Promise used to return the token array of the selected apps. If the user does not select any app, an empty array is returned. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function startAppPicker can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000003 | The user canceled the operation. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { appPicker } from '@kit.ScreenTimeGuardKit';

@Entry
@Component
struct TestPage {
  build() {
    Column() {
      Button('TestStartAppPicker')
        .onClick(() => {
            // Obtain UIAbilityContext.
            const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            // Call the startAppPicker API to display the app selection page and return the array of tokens of the apps selected by the user.
            // When AppPicker is started for the first time, no selected app tokens are passed. In this case, appSelection is an empty array.
            appPicker.startAppPicker(context, { appTokens: [] })
               .then((tokens) => {
                  // Process the success callback and print the tokens array of the apps selected by the user.
                  console.info('startAppPicker invoke success' + tokens);
               });
        })
    }
  }
}
```

#### startAppForm

startAppForm(context: common.Context, appSelection: guardService.AppInfo, appSubTitle: string, displayTrustApp: boolean): Promise<void>

Displays the permitted app redirect page. This semi-modal page converts the passed array of app tokens into their corresponding app icons and names for display. When a user taps an app icon, the system switches to the app. This function is mainly used to provide users quick access to unrestricted apps while guard strategies are active. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.2(22)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | App context (only [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) is supported). |
| appSelection | [guardService.AppInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#appinfo) | Yes | Apps displayed on the permitted app redirect page. A maximum of 100 apps are supported. **Note:** 1. If the token array contains invalid tokens (only tokens obtained via the [startAppPicker](#startapppicker) API by the same screen time guard app on the same device are considered valid), the system will automatically filter them out and use only the valid ones for app display. 2. An empty array is supported, indicating that no custom permitted apps are set and only the default permitted apps are displayed. This is a normal scenario. |
| appSubTitle | string | Yes | Subtitle of the permitted app redirect page. The value can contain a maximum of 200 characters. If the limit is exceeded, error code 1019000009 is returned. If an empty string is passed, the subtitle displays as empty. |
| displayTrustApp | boolean | Yes | Indicates whether to display apps that are unrestricted by default on the redirect page. The value **true** indicates yes and the value **false** indicates no. Currently, only Contacts is unrestricted by default. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. function startAppForm can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000003 | The user canceled the operation. |
| 1019000009 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { appPicker } from '@kit.ScreenTimeGuardKit';

@Entry
@Component
struct TestPage {
  build() {
    Column() {
      Button('TestStartAppForm')
        .onClick(() => {
             // Define the array of selected app tokens.
             // Call the startAppPicker API to obtain the corresponding app tokens and fill them in. In this example, the initialized array is empty, indicating that there are no permitted apps selected by the user.
            let selectedTokens: string[] = [];
            // Obtain UIAbilityContext.
            const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            // Call the startAppForm API to display the permitted app redirect page.
            // If the passed selectedTokens is an empty array, only the default permitted apps are displayed on the permitted app redirect page.
            appPicker.startAppForm(context, { appTokens: selectedTokens }, 'TestStartAppForm', false)
               .then(() => {
                  // Process the call success callback.
                  console.info('startAppForm invoke success');
               });
        })
    }
  }
}
```
