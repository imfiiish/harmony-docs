---
title: "Setting App Access Restrictions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-set-apps-restriction
fileName: screentimeguard-set-apps-restriction
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > App Access Restriction"
updated: "2026-12-02 11:48:48"
---
# Setting App Access Restrictions

#### Use Cases

When a screen time guard app intends to restrict access to specific apps, it can call the API for restricting app access. Screen Time Guard Kit then restricts user access to the specified apps based on the passed app tokens and restriction type.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/aH8zGkJUQpOKdREt_yiHfA/en-us_image_0000002828670473.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCB4018CBF58B7058D81B2EF01155A8258CF4FE82133329B8106DC8B84D62DD3)

The process is as follows:

1. Your app calls the app access restriction setting API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the passed restriction type and app tokens, performs restrictions accordingly, and returns the result.

#### API Description

The following table describes the app access restriction setting API.

| API | Description |
| --- | --- |
| [setAppsRestriction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#setappsrestriction)(appInfo: [AppInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#appinfo), restrictionType: [RestrictionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#restrictiontype)): Promise<void> | Sets app access restrictions. If the restriction type is blocklist, access to apps in the passed app token array is restricted. If the restriction type is trustlist, access to apps not in the passed app token array is restricted. |

If an empty app token array is passed, the API behaviors are as follows:

- If the restriction type is blocklist, no access restriction is imposed on any app. In this scenario, no effective restrictions apply.
- If the restriction type is trustlist, the access to all apps is restricted, except for apps on the built-in trustlist (such as Phone, Clock, Contacts, Settings, and Youth mode), the app that initiates screen time guard, and authorized screen time guard apps.

If a screen time guard app configures access restrictions repeatedly via this API, only the latest setting takes effect, regardless of whether the restriction type is blocklist or trustlist. If the passed app token array contains invalid tokens, a parameter error is returned.

#### Prerequisites

To set app access restrictions, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **setAppsRestriction** to set app access restrictions.
  ```
  private async restrictApps(appInfo: guardService.AppInfo): Promise<void> {
    try {
      await guardService.setAppsRestriction(appInfo, guardService.RestrictionType.BLOCKLIST_TYPE);
      // ...
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `setAppsRestriction fail, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
