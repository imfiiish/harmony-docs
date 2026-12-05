---
title: "Requesting User Authorization for the Second Time"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization-second
fileName: request-user-authorization-second
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > Requesting Application Permissions"
updated: "2026-12-02 11:53:29"
---
# Requesting User Authorization for the Second Time

If an application [requests user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization) via a dialog box using [requestPermissionsFromUser()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) and the user denies it, the application cannot show the same dialog box again with this API. The user needs to manually grant the permission in **Settings**.

The path in **Settings** is as follows:

- Path: Settings > Privacy & security > Permission (such as Location) > Application
- Path: Settings > Apps & services > Application or service

Alternatively, start the permission settings dialog box by using [requestPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissiononsetting12) and guide the user to grant the permission.

**Figure 1** Requesting user authorization for the second time

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/Pi4eEss2QPyyBadZILmlyA/en-us_image_0000002828549667.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BEE9BE6854FDD8DB94BD3FA7E79124EF264E75A1DD329DE75DAD026C09F3623)

The following sample code shows how to open the dialog box again to request ohos.permission.APPROXIMATELY_LOCATION.

```
import { abilityAccessCtrl, Context, common } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

// ···
          let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
          let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
          atManager.requestPermissionOnSetting(context, ['ohos.permission.APPROXIMATELY_LOCATION']).then((data: Array<abilityAccessCtrl.GrantStatus>) => {
            console.info(`requestPermissionOnSetting success, result: ${data}`);
          }).catch((err: BusinessError) => {
            console.error(`requestPermissionOnSetting fail, code: ${err.code}, message: ${err.message}`);
          });
```
