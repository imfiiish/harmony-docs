---
title: "Manual Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/open-permission-on-setting
fileName: open-permission-on-setting
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > Requesting Application Permissions"
updated: "2026-12-02 11:53:30"
---
# Manual Authorization

User authorization is required when an application needs to access user privacy information or use sensitive system capabilities, for example, intercepting keyboard input events. These permissions belong to the [manual_settings](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#manual_settings-manual-authorization) category.

The procedure for requesting manual_settings permissions is as follows:

1. Apply for a profile in AppGallery Connect and add ACL permissions to the profile. You need to [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) in AppGallery Connect.
2. [Declare permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) in the **module.json5** file.
3. When a running application triggers an access attempt to a target object, it must check the user's authorization status. If the permission is not granted, the application should guide the user to navigate to **Settings** to complete the authorization.
4. Check the user authorization result, and allow the next step only after the user has granted the permission to the application.

This topic elaborates steps 3 and 4.

#### Development Procedure

The following uses the permission to intercept keyboard input events as an example. Currently, this permission takes effect only on PCs and 2-in-1 devices.

1. Apply for the ohos.permission.HOOK_KEY_EVENT permission. For details about the configuration method, see [Requesting a Release Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) and [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).
2. Check whether the user has granted the permissions.
  Call [checkAccessToken()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#checkaccesstoken9) to check whether the user has already granted the permissions that your application requires. If the user has granted the permissions, directly access the target operation. Otherwise, redirect the user to **Settings** for authorization.
  ```
  import { abilityAccessCtrl, bundleManager, Permissions } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  async function checkPermissionGrant(permission: Permissions): Promise<abilityAccessCtrl.GrantStatus> {
    let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
    let grantStatus: abilityAccessCtrl.GrantStatus = abilityAccessCtrl.GrantStatus.PERMISSION_DENIED;
  
    // Obtain accessTokenID of the application.
    let tokenId: number = 0;
    try {
      let bundleInfo: bundleManager.BundleInfo =
        await bundleManager.getBundleInfoForSelf(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION);
      let appInfo: bundleManager.ApplicationInfo = bundleInfo.appInfo;
      tokenId = appInfo.accessTokenId;
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`Failed to get bundle info for self, code: ${err.code}, message: ${err.message}`);
    }
  
    // Check whether the application has been granted the permission.
    try {
      grantStatus = await atManager.checkAccessToken(tokenId, permission);
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`Failed to check access token, code: ${err.code}, message: ${err.message}`);
    }
  
    return grantStatus;
  }
  
  async function checkPermissions(): Promise<void> {
    let grantStatus: boolean = await checkPermissionGrant('ohos.permission.HOOK_KEY_EVENT') === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;// Obtain the status of the permission to intercept keyboard input events.
    if (grantStatus) {
      // If the user grants the permission, the application can access location information.
      console.info(`permission is granted.`);
    } else {
      // If the user does not grant the permission, guide the user to **Settings** for authorization.
      console.info(`permission is not granted.`);
    }
  }
  ```
3. Guide users to grant permissions in **Settings**.
  If the user does not grant the permission, the application shall notify the user that they must grant the permission to access the features on the current page and guide them to grant the corresponding permission in **Settings**. Alternatively, it shall call [openPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#openpermissiononsetting22) to display a dialog box that guides the user through the authorization process.
  The path in **Settings** is as follows:
  Path 1: **Settings** > **Privacy & security** > Permission type (for example, **Input assistance**) > Application
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/26k2qmswQBe32Te3BBb_4w/en-us_image_0000002800109774.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E0B2A40F657E0941F8CAF406255B5D4F6C394A9647AE44E4BC2074B2D45A879)
  Path 2: **Settings** > **Apps & services** > Application > Permission type (for example, **Input assistance**)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/QKZOL6DUT8eFVHwv_Ah2xw/en-us_image_0000002828549669.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=A338CA0C17EB47021276ED81EAFA88D57B651DAE8F21AC5942647E1EAE87FF3F)
  Your application can call the [openPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#openpermissiononsetting22) method in the **onWindowStageCreate()** callback of the **UIAbility** to guide the user to the **Settings** screen, or guide the user to the **Settings** screen on the UI based on service requirements.
  When requesting permissions using **onWindowStageCreate()**, the application needs to wait until the **loadContent()** or **setUIContent()** API is complete or call [openPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#openpermissiononsetting22) in **loadContent()** or **setUIContent()**. Otherwise, **openPermissionOnSetting** will fail before **Content** is loaded.
  Effect:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/m1JDr92kQCKE2cJW5z0EVg/en-us_image_0000002828669595.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=11821730C9A10BA466A0B040ABE99CF40D97AE84A83D0AB36BAE915DE0991E10)
  - In **UIAbility**, guide the user to the corresponding path in **Settings**.
    ```
    import { abilityAccessCtrl, common, Permissions, UIAbility } from '@kit.AbilityKit';
    import { window } from '@kit.ArkUI';
    import { BusinessError } from '@kit.BasicServicesKit';
    
    function openPermOnSetting(permission: Permissions, context: common.UIAbilityContext): void {
      let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      // openPermissionOnSetting decides whether to display the dialog box based on the authorization status of the permission.
      atManager.openPermissionOnSetting(context, permission).then((data) => {
        if (data === abilityAccessCtrl.SelectedResult.REJECTED) {
          // The user chooses not to go to **Settings**.
          console.info(`user not allowed.`);
        } else if (data === abilityAccessCtrl.SelectedResult.OPENED) {
          // The user chooses to go to **Settings**.
          console.info(`user allowed to setting.`);
        } else {
          // The permission has been granted and no dialog box is displayed.
          console.info(`permission is granted.`);
        }
      }).catch((err: BusinessError) => {
        console.error(`Failed to openPermissionOnSetting, code: ${err.code}, message: ${err.message}`);
      })
    }
    
    export default class OpenPermAbility extends UIAbility {
      onWindowStageCreate(windowStage: window.WindowStage): void {
        // ···
        windowStage.loadContent('openpermpages/Index', (err) => {
          openPermOnSetting('ohos.permission.HOOK_KEY_EVENT', this.context);
        // ···
        });
      }
    // ···
    }
    ```
  - On the UI, guide the user to the corresponding path in **Settings**.
    ```
    import { abilityAccessCtrl, common, Permissions } from '@kit.AbilityKit';
    import { BusinessError } from '@kit.BasicServicesKit';
    
    function openPermOnSetting(permission: Permissions, context: common.UIAbilityContext): void {
      let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      // openPermissionOnSetting decides whether to display the dialog box based on the authorization status of the permission.
      atManager.openPermissionOnSetting(context, permission).then((data) => {
        if (data === abilityAccessCtrl.SelectedResult.REJECTED) {
          // The user chooses not to go to **Settings**.
          console.info(`user not allowed.`);
        } else if (data === abilityAccessCtrl.SelectedResult.OPENED) {
          // The user chooses to go to **Settings**.
          console.info(`user allowed to setting.`);
        } else {
          // The permission has been granted and no dialog box is displayed.
          console.info(`permission is granted.`);
        }
      }).catch((err: BusinessError) => {
        console.error(`Failed to openPermissionOnSetting, code: ${err.code}, message: ${err.message}`);
      })
    }
    
    @Entry
    @Component
    struct Index {
      aboutToAppear() {
        const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
        openPermOnSetting('ohos.permission.HOOK_KEY_EVENT', context);
      }
    
      build() {
        // ···
      }
    }
    ```
4. Perform subsequent operations based on the authorization result.
  After the [openPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#openpermissiononsetting22) method is called, the application needs to check whether the permissions have been granted.
  If the user grants the permission, the application can access the location information.
  Otherwise, display a message indicating that user authorization is required, and guide the user to navigate to the corresponding path under **Settings** to enable the permission.
