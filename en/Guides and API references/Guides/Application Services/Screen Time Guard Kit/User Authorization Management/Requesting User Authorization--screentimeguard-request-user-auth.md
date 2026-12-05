---
title: "Requesting User Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth
fileName: screentimeguard-request-user-auth
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > User Authorization Management"
updated: "2026-12-02 11:48:47"
---
# Requesting User Authorization

#### Use Cases

Screen Time Guard Kit supports time management and app restriction on user devices, but you have to obtain users' explicit authorization in advance. When your app calls the API for requesting user authorization, the system displays a dialog box, informing a user of the function purpose and necessity. The functions are available after the user grants authorization. If the user rejects to grant authorization, the functions of time management and app restriction will be unavailable. During API calls for using these functions, an error code indicating user authorization not granted will be returned.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/FJ-uWvDGS0OMaOgWB_dh4g/en-us_image_0000002828670463.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=85AB02B23DA7F23B3170B02583723D4D71F8D3B861FC995E71FEAA36BC12319F)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/33inJzjdQn-DjkZ4TgtuqQ/en-us_image_0000002800270574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=209AA96ABD0F9B7B558C8458577ABD8ABBD993C0D7DE4EAD6849D6C2C94C71C9)

The process is as follows:

1. To request the access to Screen Time Guard Kit, your app needs to call the API for requesting user authorization. Then, Digital Balance is started to query the app's authorization status in the local database.
2. If the status is authorized, the result is directly returned. If the status is unauthorized, the dialog box for the user to grant authorization is displayed.
3. If the user rejects to grant authorization, the corresponding error code is returned. If the user grants authorization, the result is returned.

#### API Description

The following table describes the APIs for requesting user authorization.

| API | Description |
| --- | --- |
| [requestUserAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#requestuserauth)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext)): Promise<void> | Requests user authorization to access related APIs of Screen Time Guard Kit. |
| [requestUserAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#requestuserauth-1)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), appConfig: [AppConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#appconfig)): Promise<void> | Requests user authorization to access related APIs of Screen Time Guard Kit and configures the authorized app. |
| [getUserAuthStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#getuserauthstatus)(): Promise<[AuthStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#authstatus)> | Obtains the user authorization status. |

To modify the configuration of the authorized app, [revoke the user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-revoke-user-auth) first. Then call this API again to request user authorization again with updated configurations.

#### Development Procedure

1. Import required modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { guardService } from '@kit.ScreenTimeGuardKit';
  // ...
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call **requestUserAuth** to request user authorization.
  ```
  const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // this.isUninstallable is a Boolean variable, indicating whether the app can be uninstalled.
  guardService.requestUserAuth(context, { isSupportAppUninstall: this.isUninstallable })
    .then(async () => {
      // ...
    })
    .catch((error: BusinessError) => {
      hilog.error(0x0000, 'GuardService',
        `requestUserAuth fail, errCode is ${error.code}, errMessage is ${error.message}`);
    })
  ```
3. Obtain the user authorization status.
  ```
  public async getUserAuthStatus(): Promise<void> {
    try {
      const status = await guardService.getUserAuthStatus();
      hilog.info(0x0000, 'GuardService', `user auth status: ${status}`);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `getUserAuthStatus failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
