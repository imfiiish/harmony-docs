---
title: "Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-authorization
fileName: develop-authorization
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process > Building a Project into the ASCF Paradigm Using a Third-Party Framework (Such as uni-app and Taro)"
updated: "2026-11-19 02:50:13"
---
# Authorization

User authorization is required before certain APIs are used. These APIs are divided into multiple scopes based on their use cases. When a user grants authorization for a scope, all APIs under that scope can be called.

The permissions required for calling the APIs must be declared one by one in the project configuration file. Otherwise, the atomic service cannot obtain the authorization, resulting in the failure of API calls. For details about the permission declaration fields in the configuration file, please refer to [Declaring Permissions in the Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#declaring-permissions-in-the-configuration-file).

Before the related service functionality is executed, initiate a request for user authorization. After the user explicitly grants or rejects authorization, the authorization result is recorded in the backend and persists until the user deletes the atomic service.

The following situations may occur when APIs requiring user authorization are called:

- If the user has never granted or rejected the authorization request for this scope, no dialog will be displayed.
- If the user has granted authorization, the API can be called directly.
- If the user has rejected authorization, no dialog will be displayed, and the **fail** callback of the API will be triggered. You need to ensure compatibility with the scenario where users reject authorization.

The authorization dialog displays the permission usage declared in the user privacy protection guide of the atomic service. The permission usage description must comply with [Specifications for reason](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-for-reason).

#### Requesting Permissions

#### Guiding Users to Grant Permissions in Settings

Users can choose **Settings** > **Manage service** of an atomic service to set the permissions for the atomic service.

Call [has.openSetting](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-setting#hasopensetting) to open the **Settings** page and guide the user to set permissions.

```
has.openSetting({
  success: (res) => {
    console.info('openSetting success', res);
  },
  fail: (err) => {
    console.error('openSetting fail', err);
  },
  complete: (res) => {
    console.info('openSetting complete', res);
  }
});
```

#### Initiating a Request for User Authorization

Call [has.authorize](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-authorization#hasauthorize) to initiate a request for user authorization before the related API is called.

```
has.authorize({
  scope: 'scope.userLocation',
  success: (res) => {
    console.info('authorize success', res);
  },
  fail: (err) => {
    console.error('authorize fail', err);
  },
  complete: (res) => {
    console.info('authorize complete', res);
  }
});
```

#### Scope List

Before initiating a request for user authorization, you must declare the permissions required in the app configuration file. For details, please refer to [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

| **Scope** | **API** | **Description** | Required Permission |
| --- | --- | --- | --- |
| scope.userLocation | [has.getLocation](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-location#hasgetlocation) [MapContext.moveToLocation](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-map#mapcontextmovetolocation) [has.onWifiConnected](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-wifi#hasonwificonnected) [has.getWifiList](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-wifi#hasgetwifilist) [has.getConnectedWifi](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-wifi#hasgetconnectedwifi) [has.connectWifi](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-wifi#hasconnectwifi) | Precise geographical location | ohos.permission.LOCATION ohos.permission.APPROXIMATELY_LOCATION |
| scope.userFuzzyLocation | [has.getFuzzyLocation](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-location#hasgetfuzzylocation) [has.startLocationUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-location#hasstartlocationupdate) [has.startLocationUpdateBackground](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-location#hasstartlocationupdatebackground) | Approximate geographical location | ohos.permission.APPROXIMATELY_LOCATION |
| scope.camera | [camera](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/components-camera) component [CameraContext.takePhoto](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-camera#cameracontexttakephoto) [CameraContext.startRecord](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-camera#cameracontextstartrecord) [has.startLivenessDetection](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-ai-face-liveness-detection#hasstartlivenessdetection) | Camera | ohos.permission.CAMERA |
| scope.addPhoneCalendar | [has.addPhoneCalendar](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-calendar#hasaddphonecalendar) [has.addPhoneRepeatCalendar](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-calendar#hasaddphonerepeatcalendar) | Adding events to the calendar | ohos.permission.READ_CALENDAR ohos.permission.WRITE_CALENDAR |
| scope.bluetooth | All APIs in [Bluetooth - General](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-bluetooth) All APIs in [Bluetooth - BLE](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-ble) | Bluetooth | ohos.permission.ACCESS_BLUETOOTH |
| scope.record | [camera](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/components-camera) component [CameraContext.startRecord](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-camera#cameracontextstartrecord) [CameraContext.takePhoto](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-camera#cameracontexttakephoto) [has.startRecord](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-record#hasstartrecord) [RecorderManager.start](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-record#recordermanagerstart) [RecorderManager.pause](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-record#recordermanagerpause) [RecorderManager.resume](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-record#recordermanagerresume) [RecorderManager.stop](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-record#recordermanagerstop) | Microphone | ohos.permission.MICROPHONE |
