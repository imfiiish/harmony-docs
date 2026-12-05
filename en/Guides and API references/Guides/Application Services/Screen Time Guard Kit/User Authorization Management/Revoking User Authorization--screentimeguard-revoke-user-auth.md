---
title: "Revoking User Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-revoke-user-auth
fileName: screentimeguard-revoke-user-auth
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > User Authorization Management"
updated: "2026-12-02 11:48:56"
---
# Revoking User Authorization

#### Use Cases

When a screen time guard app intends to revoke user authorization, it can call the API for revoking user authorization. Once user authorization is revoked, the app can no longer use the screen time guard feature. If the app attempts to call APIs related to the screen time guard module, the system returns an error code indicating user authorization not granted, ensuring functional safety and privacy protection.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/qKYQUCa6TtKRNdP4ahF_gg/en-us_image_0000002800110640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=23505525949D25FB738D5DAB9C5E77711403429F3D568CF2E55B708B7BCE9DD2)

The process is as follows:

1. To cancel the access to Screen Time Guard Kit, your app calls the API for revoking user authorization. Then, Digital Balance is started to query the app's authorization status in the local database.
2. If the status is unauthorized, the result is directly returned. If the status is authorized, it is changed to unauthorized and then the result is returned.

#### API Description

The following table describes the APIs for revoking user authorization.

| API | Description |
| --- | --- |
| [revokeUserAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#revokeuserauth)(): Promise<void> | Revokes user authorization to access related APIs of Screen Time Guard Kit. |
| [getUserAuthStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#getuserauthstatus)(): Promise<[AuthStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#authstatus)> | Obtain the user authorization status. |

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **revokeUserAuth** to revoke user authorization.
  ```
  public async revokeUserAuth(): Promise<void> {
    try {
      await guardService.revokeUserAuth();
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `revokeUserAuth failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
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
