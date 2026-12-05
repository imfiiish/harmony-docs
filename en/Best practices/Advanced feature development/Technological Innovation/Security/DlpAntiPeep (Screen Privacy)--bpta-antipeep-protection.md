---
title: "DlpAntiPeep (Screen Privacy)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-antipeep-protection
fileName: bpta-antipeep-protection
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Security"
updated: "2026-11-23 13:47:42"
---
# DlpAntiPeep (Screen Privacy)

#### Overview

Since its release, HarmonyOS has continuously deepened the construction of its security and privacy capability system. From early app sandbox isolation and permission control to the data loss prevention (DLP) framework, and now to the perception-based security protection capabilities oriented to physical environments, the scope of security protection has extended from within the system to the real space where users are located.

At the same time, mobile devices have become deeply integrated into daily life. People check their account balances, read private messages, and browse personal content in public places such as subways, cafes, and conference rooms. Information on the screen may be exposed to strangers, and shoulder surfing has become an undeniable privacy threat in real life.

In this context, HarmonyOS has introduced DlpAntiPeep (screen privacy). It relies on the real-time sensing of the front camera lens to detect whether there are non-owner persons in front of the screen. When a peeping attempt is detected, the system notifies the app to proactively hide sensitive information or trigger the system-level anti-peeping mask, extending security protection from the system layer to the user's physical usage environment.

#### Scenario

#### Introduction to DlpAntiPeep

DlpAntiPeep adopts a layered design of "awareness + response." Apps can make flexible decisions based on their own service features: When a peeping attempt is detected, apps can choose to cover sensitive fields, blur images, pause playback, or directly display the system-level anti-peeping mask to cover the entire window. This flexible response mechanism means that DlpAntiPeep does not block all scenarios in a one-size-fits-all manner. Instead, it allows different types of apps to access DlpAntiPeep in the most suitable way for their specific scenarios.

#### Application Scenarios

The following lists the typical application scenarios of DlpAntiPeep. Note that these scenarios are only examples. You should flexibly use DlpAntiPeep based on the actual service features and user privacy requirements of your apps, rather than being limited to these scenarios. Any application scenario involving the display of sensitive information can consider integrating DlpAntiPeep.

1. Financial apps often contain a large amount of sensitive financial information, such as account balances, profit curves, and portfolio details. Each item of information is private data that users do not want others to know. In densely populated public places such as subways and cafes, users often have no time to check whether someone is peeking at their screens. After integrating DlpAntiPeep, an app can automatically replace sensitive digits with asterisks (****) the moment it detects a peeping attempt. Additionally, the app can optionally trigger a system-level anti-peeping mask, allowing users to view financial information with confidence in any environment. The effect is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/MrsCpYJRSu2OKeD8LMs01Q/en-us_image_0000002795564014.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D2B3E8191602A594A75A5DCA9AB9EE0EB3329D88FEDD4D6DE812315CDD606DF)
2. Short video content often reflects users' personal preferences, lifestyle habits, and even private moments. If such information is viewed by others in public places, it can cause varying degrees of privacy discomfort. After integrating DlpAntiPeep, an app can pause the display of customized push content or blur the list users focus on when a peeping event is detected. Once the peeping event is resolved, the display automatically resumes. This creates an invisible barrier for content browsing without interrupting user experience. The effect is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/koyXNTj1Sw2n5Iv1BjqBBw/en-us_image_0000002824004045.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A9A0C9D8DDB01BC6FEBC840FDA442004D71A3090A25B0622E0046E550A6BB0A)
3. Instant messaging is one of the most privacy-sensitive application scenarios. In the message list, contact names and message previews are displayed. In chat details, emotional and business communication is involved. If any of this information is read by an unintended observer, it could lead to irreparable privacy loss. After integrating the dlpAntiPeep capability, an app can hide or replace the message content with user-defined non-sensitive content when a peeping attempt is detected. This ensures that private conversations are accessible only to the two parties involved. The effect is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/OUghDr2LS0-WKvdNdrul7g/en-us_image_0000002823964063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=F216B5888A228B6EB8825587D3D593D2F2026968E8811ABF6D61D40B3C6F1C92)

#### Case Implementation

The following uses the financial scenario of user privacy security as an example to describe the complete integration solution of the [DlpAntiPeep](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-dlpantipeep-api) capability.

#### How to Implement

DlpAntiPeep belongs to [Device Security Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/device-security-api). It uses the front camera lens to analyze the situation of people in front of the screen in real time and notifies the app of the result in the form of [DlpAntiPeepStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-dlpantipeep-api#dlpantipeepstatus) enumerated values. The core advantage lies in system-level real-time awareness and application-layer flexible response. You do not need to implement face detection algorithms by yourselves. Instead, you only need to call a few APIs to add DlpAntiPeep to your apps.

The overall implementation procedure is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/UrkxysAaSbeGss93_oE7-g/en-us_image_0000002823964057.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=C252E3FE6E1F8A56322E78B397959A56A4DCAAD64FF4698FF7DF2016355114E0)

#### Development Prerequisites

Before integrating DlpAntiPeep, you need to request users to enable the function. DlpAntiPeep needs to be enabled by users in system settings, so that apps can obtain the required permissions and enable the feature. Since API version 23, you can call [requestAntiPeepOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-dlpantipeep-api#requestantipeepoptions) to display a pop-up window, in which users can enable DlpAntiPeep in system settings. This API prevents users from proactively enabling the feature in system settings.

```
// Request the system to obtain the configuration options for anti-peeping protection
const result = await dlpAntiPeep.requestAntiPeepOptions(context);
```

#### How to Develop

1. Check the device capability and switch status: Use canIUse() to check whether the device supports DlpAntiPeep, and then call isDlpAntiPeepSwitchOn() to check whether the user has enabled DlpAntiPeep. Perform subsequent initialization only when both conditions are met.
  ```
  export function canUseAntiPeep(): boolean {
    return canIUse('SystemCapability.Security.DlpAntiPeep');
  }
  ```
  ```
  export async function isAntiPeepOn(): Promise<boolean> {
    try {
      if (canUseAntiPeep()) {
        let result: boolean = await dlpAntiPeep.isDlpAntiPeepSwitchOn();
        Logger.info(TAG, `[isAntiPeepOn] isDlpAntiPeepSwitchOn success. ${result}`);
        return result;
      } else {
        return false;
      }
    } catch (err) {
      Logger.error(TAG, `[isAntiPeepOn] isDlpAntiPeepSwitchOn failed.${JSON.stringify(err)}`);
      return false;
    }
  }
  ```
2. Obtain the current anti-peeping status and register a listener: Call getDlpAntiPeepInfo() to obtain the initial status when the page is displayed.
  ```
  if (canUseAntiPeep()) {
    isAntiPeepOn().then(async (opened) => {
      if (opened) {
        let info = getAntiPeepInfo();
        // ...
      }
    })
    // ...
  }
  ```
  ```
  export function getAntiPeepInfo(): dlpAntiPeep.DlpAntiPeepStatus {
    try {
      if (canUseAntiPeep()) {
        let dlpAntiPeepStatus = dlpAntiPeep.getDlpAntiPeepInfo();
        Logger.info(TAG, `getDlpHideInfo success. ${JSON.stringify(dlpAntiPeepStatus)}`);
        return dlpAntiPeepStatus;
      } else {
        return -1;
      }
    } catch (err) {
      Logger.info(TAG, `getDlpHideInfo failed. ${JSON.stringify(err)}`);
      return -1;
    }
  }
  ```
3. Switch the display of sensitive information based on the anti-peeping status. In the status callback, when the status is DlpAntiPeepStatus.HIDE, replace the amount variable decorated with @State with ****. When the status is DlpAntiPeepStatus.PASS, restore the actual value. The ArkUI framework automatically triggers the UI refresh.
  ```
  if (canUseAntiPeep()) {
    isAntiPeepOn().then(async (opened) => {
      if (opened) {
        let info = getAntiPeepInfo();
        this.handleAntiPeepStatus(info);
        // ...
      }
    })
    // ...
  }
  ```
  ```
  private async handleAntiPeepStatus(status: dlpAntiPeep.DlpAntiPeepStatus) {
    if (canUseAntiPeep()) {
      switch (status) {
        case dlpAntiPeep.DlpAntiPeepStatus.PASS:
          this.summaryShow(true);
          this.itemsEnableShow(true);
          break;
        case dlpAntiPeep.DlpAntiPeepStatus.HIDE:
          // ...
          this.summaryShow(false);
          this.itemsEnableShow(false);
          break;
        default:
          this.summaryShow(true);
          this.itemsEnableShow(true);
          break;
      }
    } else {
      return
    }
  }
  ```
4. Implement real-time listening: Call on("dlpAntiPeep") to register a listener to ensure that the system responds immediately when the status changes and updates the content on the page.
  ```
  private antiPeepCB: AntiPeepCallback = {
    onStatusChanged: async (status: dlpAntiPeep.DlpAntiPeepStatus): Promise<void> => {
      await this.handleAntiPeepStatus(status);
    }
  };
  ```
  ```
  export function listenOnAntiPeepStatus(antiPeepCB: AntiPeepCallback): boolean {
    try {
      if (canUseAntiPeep()) {
        Logger.info(TAG, `start on('dlpAntiPeep')`);
        dlpAntiPeep.on('dlpAntiPeep', (dlpAntiPeepStatus: dlpAntiPeep.DlpAntiPeepStatus) => {
          Logger.info(TAG, `dlpAntiPeep callback: ${JSON.stringify(dlpAntiPeepStatus)}`);
          if (antiPeepCB) {
            antiPeepCB.onStatusChanged(dlpAntiPeepStatus);
          } else {
            Logger.warn(TAG, `antiPeepCB is empty`);
          }
        });
        Logger.info(TAG, `on('dlpAntiPeep') ok`);
        return true;
      } else {
        return false;
      }
    } catch (err) {
      Logger.error(TAG, `dlpAntiPeep.on failed. ${JSON.stringify(err)}`);
      return false;
    }
  }
  ```
5. (Optional) Trigger the system anti-peeping mask: When the user has enabled the anti-peeping mask and peeping is detected, call setAntiPeepMaskLayer() in the handleAntiPeepStatus() function for switching the display of sensitive information to start the system-level mask to cover the entire window. You are advised to call this API only once when the peeping state is detected, as frequent calls may affect user experience. The trigger will not be repeated until the user re-enters the page.
  ```
  case dlpAntiPeep.DlpAntiPeepStatus.HIDE:
    if (this.isShowToggle && this.isToggleOpened) {
      try {
        // The anti-peep overlay has not been triggered yet.
        if (!this.isSystemLayerTriggered && !this.isAlertDialogShow) {
          const id = AppStorage.get(ConstValues.WINDOW_ID_NAME) as number;
          this.isSystemLayerTriggered = await showSystemMaskLayer(id);
          // ...
        }
      } catch (err) {
        Logger.error(TAG, `Show mask layer error:${JSON.stringify(err)}`);
      }
    }
    // ...
    break;
  ```
  ```
  export function showSystemMaskLayer(windowId: number): Promise<boolean> {
    return new Promise((resolve) => {
      try {
        if (canUseAntiPeep()) {
          dlpAntiPeep.setAntiPeepMaskLayer(windowId).catch((err: BusinessError) => {
            Logger.error(TAG, `Execute setAntiPeepMaskLayer failed. error code:${err.code}, error message:${err.message}`);
            resolve(false);
          }).then(() => {
            Logger.info(TAG, `setAntiPeepMaskLayer success`);
            resolve(true);
          })
        } else {
          resolve(false);
        }
      } catch (err) {
        Logger.error(TAG, `Call setAntiPeepMaskLayer failed. ${JSON.stringify(err)}`);
        resolve(false);
      }
    });
  }
  ```
6. Cancel the listener when the page is destroyed: Call off("dlpAntiPeep") in the aboutToDisappear() lifecycle to cancel the listener, preventing memory leakage caused by callback triggering after the page is destroyed.

```
aboutToDisappear(): void {
  if (this.isListenOn) {
    listenOffAntiPeepStatus();
    this.isListenOn = false;
  }
  // ...
}
```

```
export function listenOffAntiPeepStatus() {
  try {
    if (canUseAntiPeep()) {
      Logger.info(TAG, `start off('dlpAntiPeep')`);
      dlpAntiPeep.off('dlpAntiPeep');
      Logger.info(TAG, `off('dlpAntiPeep') ok`);
    }
  } catch (err) {
    Logger.error(TAG, `dlpAntiPeep.off failed. ${JSON.stringify(err)}`);
  }
}
```

#### Effect Preview

The following figure shows the screen privacy effect.

|  |  |  |
| --- | --- | --- |
| Normal Display | Hidden upon Peeping | System Anti-Peeping Mask |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/buKlAJB4Td6iXMdbw4qHvA/en-us_image_0000002823964055.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A4FE48B7847C1C44634B367FCDFBC711F5AFB16C72A8A9773504ED571853493) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/z4TjfEodSWiihQX8LDbX2A/en-us_image_0000002795564008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=348D42387E3A0DFDA921C2F7C09F0FD26A2727585B024389A303B09C351C36EA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/HM6f7uuRSyGO2cnnjnYkrQ/en-us_image_0000002795404070.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=563C6738964276E76A0AB1BEDB568604D802912129ACB1F03F944A0CA04B6A90) |

Before calling any DlpAntiPeep API, you must use **canIUse('SystemCapability.Security.DlpAntiPeep')** to check the device capability. If the API is called on a device that does not support the SystemCapability, an exception will be thrown, causing the app to crash.

In the **aboutToDisappear()** lifecycle of the page component, you must call **dlpAntiPeep.off('dlpAntiPeep')** to cancel the listening. Otherwise, the callback will still be triggered after the page is destroyed, causing an exception when the status of the destroyed component is accessed.

The system anti-peeping mask triggered by **setAntiPeepMaskLayer()** is triggered only once each time the page is accessed. The **isSystemLayerTriggered** flag is used to control the triggering to avoid repeated triggering.

If you only need to debug DlpAntiPeep locally, agree to the permission application during automatic signing. If you need to use DlpAntiPeep for app release, apply for the **ohos.permission.DLP_GET_HIDE_STATUS** permission and [ACL permission](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138) in AppGallery Connect.

#### Constraints

1. API version: The API version of DlpAntiPeep must be 20 or later.
2. Currently, DlpAntiPeep is supported only on phones.
3. This feature uses low-power sensors to intelligently determine your surrounding environment. The system will only display a notification when the device owner is using the specified apps and there is a risk of being peeked at. The identification is completed entirely on the device, and users' privacy will not be disclosed.
4. The detection accuracy may be lower in situations such as when there is low light, strong light, back light, or an excessively large angle between face and the phone.
5. This feature may display a notification when it detects a portrait (for example, a character poster).

#### Summary

This section describes a complete solution for implementing DlpAntiPeep in HarmonyOS apps, covering three typical scenarios: privacy security, short video browsing, and instant messaging. The core access steps are as follows: Use **isDlpAntiPeepSwitchOn()** to check whether the user has granted authorization for enabling DlpAntiPeep, use **getDlpAntiPeepInfo()** to obtain the initial status, and use **on('dlpAntiPeep', callback)** to register a real-time listener. In the callback, flexibly control the display and hiding of sensitive information based on the enumerated values of **DlpAntiPeepStatus**.

Next, you can further explore other security capabilities in [Device Security Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/device-security-api) and design a more comprehensive privacy protection solution based on the specific service scenarios of your app.

#### Sample Code

- Anti-peeping for Sensitive Information
