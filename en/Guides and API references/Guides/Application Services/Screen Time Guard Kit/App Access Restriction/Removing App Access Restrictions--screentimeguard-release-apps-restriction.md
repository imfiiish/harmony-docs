---
title: "Removing App Access Restrictions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-release-apps-restriction
fileName: screentimeguard-release-apps-restriction
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > App Access Restriction"
updated: "2026-12-02 11:48:56"
---
# Removing App Access Restrictions

#### Use Cases

When a screen time guard app intends to remove access restrictions on managed apps, it can call the API for removing app access restrictions. Screen Time Guard Kit then removes the access restrictions on the corresponding apps based on the passed app tokens and restriction type.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/vQt4hWxHTlupMXdyFDnJXA/en-us_image_0000002800270584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=827DCD4FD99C9E2F327BF71C4BD913057FBDEBC2F9D8708FB1781C2437A50ED7)

The process is as follows:

1. Your app calls the app access restriction removal API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the input parameters to obtain the restriction type and app tokens.
3. Digital Balance checks whether an app in the passed app list is being managed by any guard strategy configured by a third-party app or Digital Balance itself. If yes, access restriction removal will not be performed for this app.
4. Digital Balance removes access restrictions for other apps in the list and returns the result.

#### API Description

The following table describes the app access restriction removal API.

| API | Description |
| --- | --- |
| [releaseAppsRestriction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#releaseappsrestriction)(appInfo: [AppInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#appinfo), restrictionType: [RestrictionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#restrictiontype)): Promise<void> | Removes app access restrictions. If the restriction type is blocklist, access restrictions are removed for apps in the passed app token array. If the restriction type is trustlist, access restrictions are removed for apps not in the passed app token array. |

If an empty app token array is passed, the API behaviors are as follows:

- If the restriction type is blocklist, no access restriction removal is performed for any app.
- If the restriction type is trustlist, access restrictions are removed for all apps, except for apps on the built-in trustlist (such as Phone, Clock, Contacts, Settings, and Youth mode), the app that initiates screen time guard, and authorized screen time guard apps.

Restriction removal must match the earlier restriction imposition. The API behaves as follows:

- The restriction type specified for removal must match the type used when the restriction was applied. Otherwise, a parameter error is returned. If setAppsRestriction has not been called to apply any restriction, a parameter error is also returned.
- To remove access restrictions for all apps previously restricted in blocklist mode, the input app token array must include all the apps currently on the blocklist.
- If the passed app token array contains tokens that were not included in the original restriction configuration (or contains invalid tokens), a parameter error is returned.

#### Prerequisites

To remove app access restrictions, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **releaseAppsRestriction** to remove app access restrictions.
  ```
  private async releaseApps(appInfo: guardService.AppInfo): Promise<void> {
    try {
      await guardService.releaseAppsRestriction(appInfo, guardService.RestrictionType.BLOCKLIST_TYPE);
      // ...
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `releaseAppsRestriction failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
