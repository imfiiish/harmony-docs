---
title: "Application Permission Request"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-security/bpta-permission-application
fileName: bpta-permission-application
lang: en
section: "Best practices > Application Security > Application Security"
updated: "2026-11-23 13:52:45"
---
# Application Permission Request

#### Overview

During HarmonyOS development, the application can use [system Pickers](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-picker), [security components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/security-component-overview), and [permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview) to access system resources or capabilities such as the camera, microphone, location, and gallery for security purposes. The permission authorization process should strictly adhere to HarmonyOS application security and privacy suggestions as well as UX design principles to ensure a reasonable and user-friendly interaction experience. This topic outlines the precautions for requesting permissions from the following aspects:

- Preferentially using system pickers or security components
- Requesting permissions at the optimal time
- Clearly stating the reason for requesting the permission
- Requesting permissions from users
- Handling upon disabled functions

#### Preferentially Using System Pickers or Security Components

The system provides Pickers and security components to simplify access to system resources without compromising security. Both system Pickers and security component rely on an independent system process. When an application starts a system Picker or displays a security component, access to the resource depends on the user's action. With the system Picker or security component, the application can access the resource without requesting explicit permissions. In addition, user involvement further bolsters privacy and security.

**System Pickers**

System Pickers provide applications an alternative way to start system resources. Because the system Pickers have been pre-authorized with related permissions, applications can temporarily access these resources without requesting the related permissions.

Currently, the system provides the Contacts Picker, map Picker, Camera Picker, scan Picker, card recognition Picker, document scan Picker, File Picker, audio Picker, and PhotoViewPicker to start system applications. For details, see [Starting a System Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/system-app-startup).

**Security Components**

Security components are a group of ArkUI components provided with certain permissions. You can integrate the security components to your application UI. When a user taps such as component, the application is automatically granted with the related permission, eliminating the need for an authorization dialog box. They can be used as special buttons that help implement authorization upon a tap.

Currently, the system provides two types of security components: [PasteButton](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pastebutton) and [SaveButton](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/savebutton).

**Use Cases**

Preferentially using system pickers or security components in the following scenarios:

1. To read or write images/videos in the media library:
  - (Recommended) Use PhotoViewPicker to read images/videos from the media library and use SaveButton for Saving Media Assets.
  - Request the ohos.permission.READ_IMAGEVIDEO or ohos.permission.WRITE_IMAGEVIDEO permission to read or write images/videos in the media library.
2. To start the system camera to take photos and record videos:
  - (Recommended) Use CameraPicker to start the system camera to take a photo or record a video.
  - To develop a camera application or develop the camera module in an application, you must request the necessary permissions. For details, see Camera Development Preparations.

#### Requesting Permissions at the Optimal Time

Applications may need to access specific system resources to implement their functions. The access to these resources requires corresponding permissions. Requesting permission at the optimal time is crucial for enhancing user experience and ensuring user privacy and security Specifically:

**Request permissions on demand.**

- Principle: Adhere to the principle of least privilege, that is, request only the permissions required by the application.
- Implementation: The requested permissions must be closely related to the functionalities of the application. Avoid requesting a large number of permissions when the application is launched for the first time. A permission should be requested when a user actually uses a feature that depends on a specific permission. For example, when a user taps the button for obtaining the current location, the scenario of viewing location information is triggered. At this point, display a dialog box to request the access to the location information.

**Respect user choices and avoid forcing permission requests.**

- Principle: Do not force users to grant permissions.
- Implementation: If a user rejects a permission request, the application should not display a pop-up window to request the permission again. A clear prompt should be added at a proper position on the page to instruct the user to enable the permission or exit the scenario where the permission is required. Guide the user to complete the authorization when they trigger the permission again. For example, after the permission application is rejected, a message is displayed above the button, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/6S4yrwiWRoWtsqOB_4zq5A/en-us_image_0000002795405148.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BA74AC2F4A04B2DBD0E2E2167DBF02BC8A2FF69F266D68DDAD3D1AF8C174176)

#### Clearly Stating the Reason for the Request

When requesting application permissions, the key to enhancing user trust and reducing the risk of rejection is clear explanation. A dialog box or prompt message should be displayed to explain why the permission is required or how the data is used.

During application development, you need to [declare permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) in the **requestPermissions** section of the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file. Next, enter the reason for using the permission according to the specifications. For details, see [Specifications for reason](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-for-reason).

When filling in the permission usage reasons, you should follow the following principles and specifications to enhance users' understanding, improve trust, reduce the permission rejection rate, and optimize the overall user experience:

- Clearly and specifically explain the actual use and scenarios for each permission request, avoiding vague or generic language. If the same permission needs to be requested in multiple scenarios, all related scenarios should be displayed when the permission is requested for the first time.
- Ensure that all statements are truthful and credible, without exaggerating or hiding the actual use of the permissions.
- Ensure that the description is concise and clear.
- Emphasize information confidentiality and security, reflecting the integrity and sense of responsibility.

Here are some positive and negative examples to illustrate how to properly state the reasons for permission requests. For details, see [Specifications and Suggestions for the reason Field](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-and-suggestions-for-the-reason-field) in the guide.

**Positive examples**

- Example 1
  Permission: Location information
  **Reason**: We need access to your location to display your current location information. This information will only be used for this app and will be kept strictly confidential.
  This example clearly explains why the application needs location information (to display your current location) and commits to the usage and scope of the information (used only for display within this application), ensuring information confidentiality. This is in compliance with the guidelines and is easy for users to understand.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Oqn12oJyTOaSKsryHJ2Xew/en-us_image_0000002824005125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6982B0E4D6DDC0C6E3D895856FAF3461FC4A2AFF79B688D7C6790C4FE8BF9BB9)

- Example 2
  Permission: Camera
  **Reason**: We need access to your camera to take photos, record videos, and perform facial recognition.
  This example clearly states the purposes of the camera permission (taking photos, recording videos, facial recognition) and emphasizes the importance of these functions in enhancing the application experience.

**Negative examples**

- Example 1:
  Permission: Location information
  **Reason**: We need to access your location information.
  Although this example is brief, it does not clearly state the specific purpose of the location information. Users might be unsure why this permission is needed. The reason lacks clarity and transparency, which does not comply with the guidelines.
- Example 2:
  Permission: Camera
  **Reason**: We need to access your camera for application functionality.
  This example is also too general and does not clearly specify which functionalities the camera permission will be used for. Users may find it difficult to judge the reasonableness of the permission request, which does not comply with the guidelines.

#### Requesting Permissions from Users

After declaring **user_grant** permissions in the configuration file, you need to request authorization from users. You can obtain the permission only after being allowed by the user. In this process, ensure that UX design is met to provide good experience for users and avoid repeated dialog boxes or asking users to manually enable permissions in settings.

When a user triggers a scenario that requires a permission, it is necessary to determine whether the permission has already been granted. If yes, the application can directly access the intended object or operation. Otherwise, user authorization is required. Call [requestPermissionsFromUser()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) to request authorization from the user. If the value of **authResults** in the return value is **0**, the user has granted the permission and the application can continue to access the target operation. If the value of **authResults** is **-1**, the user has not been granted the permission. In this case, check **dialogShownResults** in the return value. If the value is **true**, a dialog box requesting authorization has been shown to the user, but the user has denied the authorization. In this case, a message needs to be added to an appropriate location on the page to guide the user to grant the permission or exit the scenario. If **dialogShownResults** is **false**, a request authorization dialog box has not been displayed to the user. In this case, call [requestPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissiononsetting12) to display a dialog box and instruct the user to grant the permission.

Before calling the **requestPermissionOnSetting()** method, you need to call **requestPermissionsFromUser()**.

If the user taps **Allow this time**, use **requestPermissionsFromUser()** instead of **requestPermissionOnSetting()** when the permission is requested next time.

Generally, the following dialog operations are involved:

1. Allow only while in use: The application obtains the permission after the user taps this option. Moreover, calling requestPermissionsFromUser() again will not display the permission request dialog.
2. Allow this time only: The application obtains a one-time permission after the user taps this option. For details, see Requesting One-Time User Authorization. If the temporary permission has expired, a permission request dialog will be displayed when requestPermissionsFromUser() is called again.
3. Deny: The application cannot obtain the permission if the user taps this option. Moreover, calling requestPermissionsFromUser() again will not display the permission request dialog.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/QGKTlTFkTky6A0OBeSABrw/en-us_image_0000002823965133.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7AD5E87D3D03B04CC985C0A227FA1271A1455CCBE86A8B1286D623CE5ED3430)

The following figure shows the process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/M8CkFnYARXiwz3lgHsuGBw/en-us_image_0000002795405150.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A29BBEEC31E754A52B6188ECC56FD35622C29B1F368AF8F5D39CC128A8D39BD)

**Sample code**

Check whether the application has been granted with the request permission.

```
// Verify if the application has been granted permission.
checkPermissionGrant(): void {
  let hasPermission = false;
  let tokenId: number = 0;
  try {
    let bundleInfo: bundleManager.BundleInfo =
      bundleManager.getBundleInfoForSelfSync(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION);
    let appInfo: bundleManager.ApplicationInfo = bundleInfo.appInfo;
    tokenId = appInfo.accessTokenId;
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    hilog.error(0x0000, 'Index',
      `Failed to get bundle info for self. Code is ${err.code}, message is ${err.message}`);
  }

  try {
    let atManager = abilityAccessCtrl.createAtManager();
    let approximatelyLocation = atManager.checkAccessTokenSync(tokenId, 'ohos.permission.APPROXIMATELY_LOCATION');
    let location = atManager.checkAccessTokenSync(tokenId, 'ohos.permission.LOCATION');
    hasPermission = approximatelyLocation === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED &&
      location === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    hilog.error(0x0000, 'Index', `Failed to check access token. Code is ${err.code}, message is ${err.message}`);
  }
  if (hasPermission) {
    this.isLocationToggle();
  } else {
    this.requestPermissions();
  }
}
```

Request authorization from the user.

```
// Requests location permissions from the user.
requestPermissions(): void {
  let atManager = abilityAccessCtrl.createAtManager();
  try {
    atManager.requestPermissionsFromUser(this.context, ['ohos.permission.APPROXIMATELY_LOCATION',
      'ohos.permission.LOCATION']).then((data) => {
      if (data.authResults[0] === -1 || data.authResults[1] === -1) {
        if (data.dialogShownResults && (data.dialogShownResults[0] || data.dialogShownResults[1])) {
          this.isShowPermissions = true;
          if(data.authResults[0] === -1){
            this.permissionsMessage = $r('app.string.obtain_location_permission');
          } else {
            this.permissionsMessage = $r('app.string.obtain_precise_positioning')
          }
        } else {
          this.openPermissionsSetting();
          return;
        }
      } else {
        this.isShowPermissions = false;
      }
      if (data.authResults[0] !== 0) {
        return;
      }
      this.isLocationToggle();
    }).catch((err: Error) => {
      hilog.error(0x0000, 'Index', 'requestPermissionsFromUser err:' + JSON.stringify(err));
    });
  } catch (err) {
    hilog.error(0x0000, 'Index', 'requestPermissionsFromUser err:' + JSON.stringify(err));
  }
}
```

Guide the user to grant the permission.

```
// The permission setting dialog box is displayed.
private openPermissionsSetting(): void {
  let atManager = abilityAccessCtrl.createAtManager();
  atManager.requestPermissionOnSetting(this.context, ['ohos.permission.APPROXIMATELY_LOCATION',
    'ohos.permission.LOCATION']).then((data: Array<abilityAccessCtrl.GrantStatus>) => {
    if (data[0] === -1 && data[1] === -1) {
      this.isShowPermissions = true;
      this.permissionsMessage = $r('app.string.obtain_location_permission');
      return;
    } else if (data[0] === 0 && data[1] === -1) {
      this.isShowPermissions = true;
      this.permissionsMessage = $r('app.string.obtain_precise_positioning');
    } else {
      this.isShowPermissions = false;
    }
    this.isLocationToggle();
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'Index', 'data:' + JSON.stringify(err));
  });
}
```

#### Handling upon Disabled Functions

If a user enables **Super Privacy** or disables the global switch of **Camera**, **Microphone**, or **Location** in system settings, the application cannot access the system resource even if the application has the related permissions. The application needs to detect this state and remind the user through appropriate means (such as displaying a global switch dialog or providing descriptive text to guide the user to enable the global switch) to assist in enabling the corresponding global switch. Therefore, it is necessary to check whether the global switch is disabled before the related API is called. If the global switch is disabled, call [requestGlobalSwitch()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestglobalswitch12) to enable it. Then, call the required API. The following figure shows the process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/JuQKrimoQxqSeyEOqntKRA/en-us_image_0000002795565088.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C115D7F3A57195C9314A1A2967F8472CBFD21A4D61D850B7F4F18A61980573B6)

Use the following methods to check whether the global switches are enabled:

Location: Call [geoLocationManager.isLocationEnabled()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerislocationenabled) to check whether the location service is enabled. If **true** is returned, the location service is enabled. If **false** is returned, the location service is disabled.

Camera: Call [isCameraMuted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#iscameramuted) to check whether the camera is disabled. If **true** is returned, the camera is disabled. If **false** is returned, the camera is enabled.

Microphone: [isMicrophoneMute()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiovolumegroupmanager#ismicrophonemute9) is used to query the current mute status of the microphone. The value **true** means that the microphone is muted; the value **false** means the opposite.

**Sample code**

The following example demonstrates how to do if the location service is disabled.

```
// Obtain current location switch status and pull up the global switch to set the pop-up box.
isLocationToggle(): void {
  let atManager = abilityAccessCtrl.createAtManager();
  let isLocationEnabled = true;
  try {
    isLocationEnabled = geoLocationManager.isLocationEnabled();
  } catch (error) {
    let err = error as BusinessError;
    hilog.error(0x0000, 'Index', `isLocationEnabled failed, error code=${err.code}, message=${err.message}`);
  }
  if (!isLocationEnabled) {
    atManager.requestGlobalSwitch(this.context, abilityAccessCtrl.SwitchType.LOCATION).then((data: boolean) => {
      if (data) {
        this.isShowLocation = false;
        this.getLocation();
      } else {
        this.isShowLocation = true;
        this.locationServiceMessage = $r('app.string.open_location_services');
      }
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'Index', 'data:' + JSON.stringify(err));
    });
  } else {
    this.isShowLocation = false;
    this.getLocation();
  }
}

getLocation(): void {
  let request: geoLocationManager.SingleLocationRequest = {
    'locatingTimeoutMs': 10000,
    'locatingPriority': geoLocationManager.LocatingPriority.PRIORITY_LOCATING_SPEED
  };
  // Get current location.
  geoLocationManager.getCurrentLocation(request).then((location) => {
    this.latitude = location.latitude;
    this.longitude = location.longitude;
    let reverseGeocodeRequest: geoLocationManager.ReverseGeoCodeRequest = {
      'locale': this.systemLanguages.toString().includes('zh') ? 'zh' : 'en',
      'latitude': this.latitude,
      'longitude': this.longitude,
      'maxItems': 1
    };
    // Call the inverse geocoding service to convert coordinates into geographic descriptions.
    geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest).then((data) => {
      if (data[0].placeName) {
        this.currentLocation = data[0].placeName;
      }
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'Index', 'GetAddressesFromLocation err:' + JSON.stringify(err));
    });
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'Index', 'Promise getCurrentLocation err:' + JSON.stringify(err));
  })
}
```

#### Sample Code

- Requesting a Permission
