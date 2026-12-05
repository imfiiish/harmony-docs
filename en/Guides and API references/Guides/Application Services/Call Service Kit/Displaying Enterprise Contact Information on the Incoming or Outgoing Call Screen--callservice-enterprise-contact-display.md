---
title: "Displaying Enterprise Contact Information on the Incoming or Outgoing Call Screen"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/callservice-enterprise-contact-display
fileName: callservice-enterprise-contact-display
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit"
updated: "2026-12-02 11:48:21"
---
# Displaying Enterprise Contact Information on the Incoming or Outgoing Call Screen

This function is available only for enterprise app developers.

#### Use Cases

When an incoming or outgoing call is made, information about contact persons who have installed an enterprise app will be displayed. This helps the user identify the caller or callee more easily, enabling a quicker response and improving internal communication efficiency.

Only one contact person is displayed on the incoming/outgoing call screen or banner. If the same contact person exists in multiple apps, the apps will be sorted lexicographically by app package name, and the first result will be displayed.

#### API Description

| API | Description |
| --- | --- |
| [onQueryCallerInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability#onquerycallerinfo)(phoneNumber: string): Promise<CallerInfo> | Queries contact information. |
| [queryNumberIdentifySwitchState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-numberldentify#querynumberidentifyswitchstate) (context: Context):SwitchState | Queries the status of the unknown number and information identification switch and the status of the app number identification switch that calls this API. |
| [isSupportEnterpriseNumberIdentify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-numberldentify#issupportenterprisenumberidentify)(context: Context): Promise<boolean> | Queries whether the enterprise caller information display permission has been enabled. |

#### Requesting the Permission

The capability of displaying enterprise caller information is subject to restrictions. To use this capability, submit a request in AppGallery Connect as follows:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/) and click **Development and services**.
2. Select your project from the project list. In the app list, select the app for which you want to request the enterprise caller information display capability.
3. Go to **Project settings** > **Manage open capabilities**, and click **Request** next to **Enterprise caller information display**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/rIFTpG2pTj-CQNcM86KFDQ/en-us_image_0000002828670153.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=C37CE894E4DEEBE850A4A376764388942D5E661EBD5DC597E4A09BE95C76FF34)

1. In the dialog box that is displayed, enter the required information based on your service needs and click Submit in the upper right corner. We will get back to you within three working days.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/6nDRpIkSQjOt2NcOUrEaMw/en-us_image_0000002800270262.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE5D2684A494E635551D77D938F102F2E3A27CFE4F769633B6E9A1F63ECF302C)

#### Replacing the Debug Profile

After the enterprise caller information display capability is successfully applied for, you need to [request a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-debugprofile-0000001914423102) again. Then, replace the debug profile in DevEco Studio with the new one.

#### Development Procedure

1. Create a custom component of the [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) type in the project, inherit [CallerInfoQueryExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability#callerinfoqueryextensionability), and override the **onQueryCallerInfo** method.
  **NOTE**
  When the **onQueryCallerInfo** method is called, the system first creates an **AbilityStage** instance for the app. Therefore, avoid adding overly complex or time-consuming logic within **AbilityStage** to prevent call timeouts.
  Sample code:
  ```
  import { CallerInfoQueryExtensionAbility, CallerInfo } from '@kit.CallServiceKit';
  
  export default class EntryCallerInfoQueryExtAbility extends CallerInfoQueryExtensionAbility {
   // During incoming or outgoing calls, the system dialer app actively calls this API to query enterprise contact information.
    async onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo> {
      return new Promise<CallerInfo>((resolve, reject) => {
        let isSuccess = true;
        // Implement the service logic for querying enterprise contact persons by mobile number.
        if (isSuccess) {
          // If the query is successful, return the result.
          resolve({
            contactName:'Zhang San',
            employeeId:'E123456',
            department:'Development Dept.',
            position:'Assistant engineer'
          });
        } else {
          // If the query fails, return the error.
          reject('error reason');
        }
      });
    }
  }
  ```
2. Register **extensionAbilities** in the app configuration file **module.json5**. For details, see [module.json5 Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file).
  Configuration file example:
  ```
  {
      "extensionAbilities": [
        {
          "name": "EntryCallerInfoQueryExtAbility",
          "srcEntry": "./ets/callerinfoquery/EntryCallerInfoQueryExtAbility.ets",
          "type": "callerInfoQuery"
        }
      ]
  }
  ```
  - type should be set to callerInfoQuery, indicating the extension type CallerInfoQueryExtensionAbility.
  - srcEntry is the path to the ExtensionAbility component specified in the preceding step.
3. On the debugging device, open the **Phone** app, tap the **More** icon in the upper-right corner, choose **Settings**, and go to the section for unknown number and information identification. Alternatively, you can use the capability of [redirecting to the unknown number and information identification page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/callservice-enterprise-app-redirection). Once there, enable the feature for unknown number and information identification to proceed with your debugging.
