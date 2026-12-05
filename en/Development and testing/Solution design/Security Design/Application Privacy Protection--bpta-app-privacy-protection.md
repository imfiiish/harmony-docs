---
title: "Application Privacy Protection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-app-privacy-protection
fileName: bpta-app-privacy-protection
lang: en
section: "Development and testing > Solution design > Security Design"
updated: "2026-11-23 13:54:22"
---
# Application Privacy Protection

#### Overview

As mobile devices and related services (such as mobile payment and device cloud) become more prevalent, the importance of user privacy protection has become increasingly prominent. Privacy protection is a crucial measure to respect individual rights, enhance user trust, and ensure personal information security, as well as a requirement of laws and regulations. The leakage and misuse of personal information may lead to adverse consequences, such as fraud, identity theft, and malicious advertising.

HarmonyOS attaches great importance to user privacy, which is a fundamental right of users. Privacy protection can reduce the risk of personal information abuse, protect users' property and interests, help establish good user relationships, and protect the interests of users and enterprises.

To better protect app privacy, you need to understand the following basic information:

1. Privacy data: By sensitivity level, personal data is classified into sensitive data and general personal data. Sensitive data includes health, sexual activity, personal genetics, religious beliefs, and biometric characteristics.
2. Privacy protection principles
3. Privacy protection measures: suggestions, methods, and best practices for privacy protection.

#### Privacy Protection Principles

Incorporate privacy considerations into the design and development from the outset. Follow privacy protection rules throughout app development. When an app is launched, it will be reviewed against these rules. If it does not meet requirements, it cannot be released. The privacy protection principles for HarmonyOS apps prioritize control, transparency, and data minimization. When developing apps, adhere to the following principles:

1. Maintain transparency in data collection and use.
  When collecting personal data, your app shall notify users of how their personal information will be used.
2. Minimize data collection and use.
  Collect only the data that is necessary for a specific purpose. You shall apply anonymization or pseudonymization to personal data to reduce risks. You shall only collect and process personal data that is necessary.
3. Ensure appropriate data processing and control.
  Obtain clear and informed consent from users before collecting or using their personal data. Users retain complete control over their data.
4. Ensure data security.
  Technically ensure data processing security, including encrypted data storage and secure data transfer. Enable security mechanisms or measures by default.
5. Preferentially process data locally.
  In app development, process data locally whenever possible. For data that cannot be processed locally and needs to be uploaded to the cloud, follow the principle of data minimization. Do not enable cloud upload by default.
6. Protect minors' data and ensure their privacy.
  If your app is designed for minors or it identifies that the end user is a minor based on the collected age data, you shall particularly consider and analyze the issues related to protection of minors' personal data based on the laws in the country or region of the target market.

#### Common Privacy Protection Methods

The following lists some common methods for protecting app privacy.

1. Use the privacy statement to obtain authorization.
  When collecting personal data, your app shall notify users of how their personal information will be used. For example, when an app is started, a privacy statement dialog box can be used to describe the use and collection of sensitive data. Data can be obtained only after user consent is obtained.
2. Reduce the app's access to location information permissions.
  Use approximate location for apps that are not strongly location-dependent (such as navigation and fitness apps).
3. Reducing the use of storage permissions
  Too many storage access permissions may cause user privacy data leakage. Therefore, the use of storage permission should be reduced to request only the data required by the app. You can use [Picker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker) to reduce the permission to access user storage data.
4. Dynamically request sensitive permissions.
  When requesting sensitive permissions, comply with data collection minimization. Request only the permissions required for obtaining necessary information or resources to reduce permission abuse and sensitive data leakage.
5. Encrypt data.
  Technically ensure data processing security, including encrypted data storage and secure data transfer. Enable security mechanisms or measures by default.
  Encrypt sensitive data before it is stored. For details, see [Application Data Security](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-app-data-security).

#### Privacy Protection

Below are some best practices of privacy protection for reference.

#### Using the Privacy Statement to Obtain Authorization

When a user installs or uses an app, the app may request to access sensitive permissions, such as camera, microphone, contacts, and location. In the privacy statement dialog box, the app needs to notify users of the authorization purpose and usage in advance so that users can fully understand how their personal data will be used by the app.

The functions of the privacy statement pop-up window are as follows:

1. Enhance user control: The privacy statement pop-up window allows users to authorize or deny apps to access sensitive permissions, thereby enhancing control over personal data.
2. Protect user privacy: The privacy statement pop-up window ensures that users can understand how apps use personal data before agreeing to authorization, preventing data abuse and protecting privacy rights.
3. Enhance transparency: The privacy statement pop-up window provides users with the transparency of data usage of apps. With detailed descriptions and explanations in the pop-up window, users can understand the permissions required by the app and the purpose of use and grant permissions without any worries.

The privacy statement pop-up window in HarmonyOS aims to protect users' privacy rights and enhance users' control over personal data. It provides transparency and options, enabling users to understand the permission requirements of apps and decide whether to grant permissions.

For example, in [HMOS World](https://gitcode.com/harmonyos_samples/hmosworld), a privacy statement pop-up window is used. For details, see [SafePage.ets](https://gitcode.com/harmonyos_samples/hmosworld/blob/master/HMOSWorld/Application/products/phone/src/main/ets/pages/SafePage.ets). When an app is launched for the first time, this dialog box is displayed. The app can be used only after the user's consent is obtained.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Ua9ApZz4R_K3a7Ihpvl95g/en-us_image_0000002795566034.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4426259566C786ADB0018FD4472D40A2F9A4AC6FB39CD9DC0CF2F1092FA5F7B)

#### Reducing the Application's Access to Location Information Permissions

Restricting the location information access permission of the app helps protect personal privacy.

To protect user privacy and data security, request the location permission only when location information is essential for app running. Clearly explain to users why access to location information is necessary.

You can use approximate positioning to reduce the app's access to location information permissions.

**Using Approximate Positioning to Obtain Location Information**

In most location-related scenarios, only the access permission for approximate location information is required. For example, the weather app can provide accurate weather forecasts based on the city or region where the user is located without knowing the specific longitude and latitude. Since API version 9, HarmonyOS can use the approximate positioning to provide an estimated user location within 5 kilometers for an app. This precision is sufficient for many app functions.

Table 1 Requesting location permissions

| Target API Level | **Location Permission** | Result | Location Accuracy |
| --- | --- | --- | --- |
| Earlier than 9 | ohos.permission.LOCATION | Successful | Location accurate to meters |
| 9 and later | ohos.permission.LOCATION | Failed | No location obtained |
| 9 and later | ohos.permission.APPROXIMATELY_LOCATION | Successful | Location accurate to 5 kilometers |
| 9 and later | ohos.permission.APPROXIMATELY_LOCATION and ohos.permission.LOCATION | Successful | Location accurate to meters |

Since API version 9, when an app requests both the **ohos.permission.APPROXIMATELY_LOCATION** and **ohos.permission.LOCATION** permissions, the precise location of a user can be obtained. The location is accurate to meters. If an app only requests the **ohos.permission.APPROXIMATELY_LOCATION** permission, the permission dialog box will ask only the approximate location permission. If the user grants the permission, the approximate location permission will be granted for the app. The following shows the pop-up windows in these two cases.

**Figure 1**Permission request pop-up windows

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/QJ5f8VvaQKS0mkqZV881vw/en-us_image_0000002795404448.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0BB6D2B5CE22FC3DB785A6CAA20F0FF58B3E26820B17861F9DCF9F66EA79FB4)

The following describes how to request the approximate location permission:

1. Declare the **ohos.permission.APPROXIMATELY_LOCATION** permission in the **module.json5** configuration file.
  ```
  {
    "module": {
      // ...
      "requestPermissions": [
        {
          "name": "ohos.permission.APPROXIMATELY_LOCATION",
          "reason": "$string:location_reason",
          "usedScene": {
            "abilities": [
              "EntryAbility"
            ],
            "when": "always"
          }
        },
        // ...
      ]
    }
  }
  ```
2. Dynamically request the **ohos.permission.APPROXIMATELY_LOCATION** permission in the code block that requires the location information.
  ```
  const accessManager = abilityAccessCtrl.createAtManager();
  
      accessManager.requestPermissionsFromUser(this.getUIContext().getHostContext(),
        ['ohos.permission.APPROXIMATELY_LOCATION'])
        .then((data) => {
          let grantStatus: Array<number> = data.authResults;
          if (grantStatus.length > 0 && grantStatus[0] === 0) {
            // The user is authorized to continue to access the target operation
            hilog.info(0x0000, '[AppPrivacyProtection]', 'request permissions granted');
            // ...
          } else {
            // The user rejects the authorization
            hilog.info(0x0000, '[AppPrivacyProtection]', 'request permissions denied');
            // ...
          }
          hilog.info(0x0000, '[AppPrivacyProtection]', `request permissions result: ${JSON.stringify(data)}`);
        })
  ```
3. Obtain location information. The APIs for obtaining location information in approximate positioning and precise positioning are the same, but the precision of the returned results is different.
  ```
  let requestInfo: geoLocationManager.LocationRequest = {
    'priority': geoLocationManager.LocationRequestPriority.FIRST_FIX,
    'scenario': geoLocationManager.LocationRequestScenario.UNSET,
    'timeInterval': 1,
    'distanceInterval': 0,
    'maxAccuracy': 0
  };
  geoLocationManager.getCurrentLocation(requestInfo).then(result => {
    hilog.info(0x0000, '[AppPrivacyProtection]',
      `geoLocation current location. result: ${JSON.stringify(result)}`);
    // ...
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, '[AppPrivacyProtection]',
      `geoLocation getCurrentLocation. errCode = ${error.code}, errMessage = ${error.message}.`);
  });
  ```

For details about how to request permissions, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).

#### Reducing the Use of Storage Permissions

After obtaining the storage permission, an app can read all files, including all photos, on the internal storage of a mobile phone. This poses a privacy risk: the app can analyze user files and images without user's awareness and steal user privacy.

Users usually do not want to grant apps the permission to access all their photos and videos. Therefore, HarmonyOS introduces Picker after API version 9 to minimize data leakage while ensuring normal data access requirements of users, reducing the authorization granularity by narrowing down the authorization scope. For example, when a user sends an image, the app only needs to access the image that the user wants to send.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/LK6KlF0PSmGVRNvfVluQew/en-us_image_0000002823964435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB2906391ACCAB59785C387447FBB7A7C6C54F2A8FC47C193413AA6F1A3394E2)

The sample code is as follows:

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct PickerDemo {
  @State imageUri: string = '';

  build() {
    RelativeContainer() {
      Image(this.imageUri)
      // ...
      Button($r('app.string.select_picture'))
      // ...
        .onClick(() => {
          const photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
          photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE;
          photoSelectOptions.maxSelectNumber = 5;
          const photoViewPicker = new photoAccessHelper.PhotoViewPicker();
          photoViewPicker.select(photoSelectOptions).then(photoSelectResult => {
            this.imageUri = photoSelectResult.photoUris[0];
            hilog.info(0x0000, '[AppPrivacyProtection]',
              `PhotoViewPicker.select successfully, imageUri: ${this.imageUri}`);
          }).catch((err: BusinessError) => {
            hilog.error(0x0000, '[AppPrivacyProtection]',
              `PhotoViewPicker.select failed. errCode = ${err.code}, errMessage = ${err.message}.`);
          })
        })
    }
    // ...
  }
}
```

#### Dynamically Requesting Sensitive Permissions

Sensitive permissions involve access to personal data (such as photos, contacts, calendars, user's phone number, and SMS messages) and sensitive capabilities (such as the camera and microphone). Therefore, pay attention to the request of sensitive permissions.

1. Determine an appropriate permission scope: An app should request only the required sensitive permission scope and limit the scope of permissions to the necessary minimum. This reduces the risk of permission abuse and data leakage.
2. Explicitly explain the purpose of the permission: An app should clearly and explicitly describe the purpose of each sensitive permission and provide this information in the privacy policy and other locations.

Declare the camera permission in the **module.json5** configuration file and specify the usage in the **reason** field.

```
{
  "module": {
    // ...
    "requestPermissions": [
      // ...
      {
        "name": "ohos.permission.CAMERA",
        "reason": "$string:camera_reason",
        "usedScene": {
          "abilities": [
            "EntryAbility"
          ],
          "when": "always"
        }
      }
    ]
  }
}
```

```
// string.json
{
  "string": [
    {
      "name": "camera_reason",
      "value": "The camera permission is required to obtain images for QR code scanning."
    }
  ]
}
```

Dynamically request the camera permission in the touch event of the barcode scanning component.

```
accessManager.requestPermissionsFromUser(this.getUIContext().getHostContext(), ['ohos.permission.CAMERA'])
  .then((data) => {
    let grantStatus: Array<number> = data.authResults;
    if (grantStatus.length > 0 && grantStatus[0] === 0) {
      hilog.info(0x0000, '[AppPrivacyProtection]', 'request permissions granted');
    } else {
      hilog.info(0x0000, '[AppPrivacyProtection]', 'request permissions denied');
      // ...
    }
  })
```

#### Summary

This topic describes the importance of privacy protection, lists some common practices of privacy protection, and provides several best practices of privacy protection:

- Using the privacy statement to obtain authorization
- Reducing the app's access to location information permissions
- Reducing the use of storage permissions
- Dynamically requesting sensitive permissions

Note that these are only some common HarmonyOS privacy best practices, and the specific implementation policies may vary depending on the specific requirements of apps, laws and regulations. You should take more comprehensive and specific privacy protection measures based on your app type and target user, combined with applicable privacy regulations.

#### Sample Code

- Application Privacy Protection
