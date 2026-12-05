---
title: "Configuring the Target App List (Available Only to Enterprise Apps)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-app-sharing-mode
fileName: share-app-sharing-mode
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share > Content Sharing Initiation by a Host App"
updated: "2026-12-02 11:49:36"
---
# Configuring the Target App List (Available Only to Enterprise Apps)

#### Use Cases

This function is available only to enterprise apps. Starting from version 6.0.1(21), a host app developer can configure the target app list (supporting up to 50 target apps). After the configuration, only the target apps in the list can be displayed in the recommendation area and sharing mode area of the system sharing panel.

#### Permission Application

This capability is restricted currently. To use it, you need to apply for the **ohos.permission.SET_SYSTEMSHARE_APPLAUNCHTRUSTLIST** permission.

This permission is used by a host app to restrict the supported target apps. This permission is available only to enterprise apps, enabling them to restrict target apps to a set of trusted apps for secure internal data sharing.

When applying for the permission, you need to enter the enterprise app information and its application scenario in **reasonPrompt**. For example, the permission is used by the XXX enterprise app to restrict sharing of the enterprise's internal information only within the enterprise.

For details about how to apply for a restricted permission, please refer to [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).

#### Sample Code

1. Declare the permission required by your app under **requestPermissions** in the **module.json5** file. For details, please refer to [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).
  ```
  {
    "module": {
      // ...
      "requestPermissions": [
        {
          "name": "ohos.permission.SET_SYSTEMSHARE_APPLAUNCHTRUSTLIST",
          "reason": '$string:permission_reason_set_system_share_app_launch_trust_list'
        },
      ]
    }
  }
  ```
2. Set the **appLaunchTrustInfo** parameter to specify the target apps that can be displayed on the sharing panel.
  ```
  import { common } from '@kit.AbilityKit';
  import { systemShare } from '@kit.ShareKit';
  import { uniformTypeDescriptor as utd } from '@kit.ArkData';
  
  @Component
  export default struct Index {
    private share() {
      // Construct ShareData. You need to configure a valid data record.
      let data: systemShare.SharedData = new systemShare.SharedData({
        utd: utd.UniformDataType.PLAIN_TEXT,
        content: 'Hello HarmonyOS'
      });
      let uiContext: UIContext = this.getUIContext();
      // Build ShareController.
      let controller: systemShare.ShareController = new systemShare.ShareController(data);
      let context: common.UIAbilityContext = uiContext.getHostContext() as common.UIAbilityContext;
      // Display the sharing panel.
      controller.show(context, {
        previewMode: systemShare.SharePreviewMode.DEFAULT,
        selectionMode: systemShare.SelectionMode.SINGLE,
        appLaunchTrustInfo: ['5765880207853060000', '1171817433862770000'], // This is only an example of appidentifiers of target apps.
      })
    }
  
    build() {
      Button('share').onClick(() => {
        this.share();
      })
    }
  }
  ```
