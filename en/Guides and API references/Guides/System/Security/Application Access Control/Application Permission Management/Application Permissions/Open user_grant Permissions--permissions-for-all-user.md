---
title: "Open user_grant Permissions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user
fileName: permissions-for-all-user
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > Application Permissions"
updated: "2026-12-02 11:53:25"
---
# Open user_grant Permissions

All the permissions in this topic are available to all applications and granted by the user.

This type of permissions must be declared in the application installation package and authorized by the user in a dialog box during the running of the application. The application has the permission only after the user has granted the permission.

#### Request Mode

The [user_grant permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#user_grant-user-authorization) are permissions granted by users. For details about how to request this type of permissions, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) > [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).

#### ohos.permission.ACCESS_BLUETOOTH

Allows an application to access Bluetooth.

This permission enables features such as scanning, discovering, pairing with, and connecting to nearby Bluetooth devices, as well as advertising and scanning for Bluetooth Low Energy devices.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 10

#### ohos.permission.MEDIA_LOCATION

Allows an application to access geographical locations in the user's media file.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 7

#### ohos.permission.APP_TRACKING_CONSENT

Allows an application to read the open anonymous device identifier (OAID).

When applying for this permission, whether a dialog box is displayed to request authorization from the user depends on whether the application is required to request association.

- If not, the system does not display a dialog box when an application requests a permission. The application permission is granted by default.
- If yes, the system will display a dialog box when an application requests permissions. The application can be granted permissions only after the user confirms the request.

You can check whether the application is required to request association on the **Settings** > **Privacy & security** > **Activity tracking** screen.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 9

#### ohos.permission.ACTIVITY_MOTION

Allows an application to read the current workout status of the user, such as detecting whether the user is working out and recording the number of steps the user has taken.

For example, the application can determine whether the user is in motion or to record the number of steps that the user has walked.

**Permission level**: normal

**Authorization mode**: user_grant

**Supported devices**: phone | PCs/2-in-1 devices | tablets | TV | wearable

**Valid since**: 7

#### ohos.permission.CAMERA

Allows an application to use the camera.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 9

#### ohos.permission.DISTRIBUTED_DATASYNC

Allows the application data to be exchanged between devices.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 7

#### ohos.permission.LOCATION_IN_BACKGROUND

Allows an application running in the background to obtain the device location.

**Procedure**:

1. [Declare permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) in the **module.json5** file.
  You must request the foreground location permission before requesting the background location permission. Therefore, you must declare both of them. The foreground location permissions include the following:
  - Apply for the foreground approximate location permission: Declare ohos.permission.APPROXIMATELY_LOCATION.
  - Apply for the foreground precise location permission: Declare both the ohos.permission.APPROXIMATELY_LOCATION and ohos.permission.LOCATION permissions.
2. The application calls [requestPermissionsFromUser()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) to display a dialog box to request the foreground location permission from the user.
3. If the user clicks to allow the application to use the foreground location permission in the pop-up window, the application can guide the user to grant the background location permission in the system settings. If the user denies the application's use of the foreground location permission, the application can guide the user to grant the permission in the system settings, or call [requestPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissiononsetting12) to open the permission settings pop-up window again to guide the user to grant the permission.

The system provides the continuous task mechanism. For applications that need to use the location in the background, you can request the continuous task of the **LOCATION** type and the foreground location permission to obtain the location in the background without requesting the background location permission. For details, see [Continuous Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task).

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 7

#### ohos.permission.LOCATION

Allows an application to obtain the device location.

**Prerequisites**: This permission must be requested with [ohos.permission.APPROXIMATELY_LOCATION](#ohospermissionapproximately_location).

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 7

#### ohos.permission.APPROXIMATELY_LOCATION

Allows an application to obtain the approximate location information of a device.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 9

#### ohos.permission.MICROPHONE

Allows an application to access the microphone.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 8

#### ohos.permission.READ_CALENDAR

Allows an application to read Calendar data.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 8

#### ohos.permission.WRITE_CALENDAR

Allows an application to add, remove, and modify Calendar events.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 8

#### ohos.permission.READ_HEALTH_DATA

Allows an application to obtain users' health data, such as heart rate.

**Permission level**: normal

**Authorization mode**: user_grant

**Supported devices**: phone | PCs/2-in-1 devices | tablets | TV | wearable

**Valid since**: 7

#### ohos.permission.ACCESS_NEARLINK

Allows an application to access and use NearLink, such as device pairing and connecting to nearby devices.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 12

#### ohos.permission.READ_WRITE_DOWNLOAD_DIRECTORY

Allows an application to access the **Download** directory and its subdirectories in the public directory.

The permission level has changed. To ensure compatibility, request this permission by following the procedure in [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl) in the current version.

**Permission level**: normal

**Authorization mode**: user_grant

**Supported devices**: PCs/2-in-1 devices | tablets

**Valid since**: 11

**Changelog**: The permission level is system_basic in API version 11, and is changed to normal since API version 12.

#### ohos.permission.READ_WRITE_DOCUMENTS_DIRECTORY

Allows an application to access the **Documents** directory and its subdirectories in the public directory.

The permission level has changed. To ensure compatibility, request this permission by following the procedure in [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl) in the current version.

**Permission level**: normal

**Authorization mode**: user_grant

**Supported devices**: PCs/2-in-1 devices | tablets

**Valid since**: 11

**Changelog**: The permission level is system_basic in API version 11, and is changed to normal since API version 12.

#### ohos.permission.CUSTOM_SCREEN_CAPTURE

Allows an application to capture screen information.

With this permission, the application can perform operations such as taking screenshots.

**Permission level**: normal

**Authorization mode**: user_grant

**Supported devices**: PCs/2-in-1 devices | tablets | phones

**Valid since**: 14

**Changelog**: This permission is available only on tablets and PCs/2-in-1 devices from API versions 14 to 20. Since API version 21, this permission is also available on phones.

#### ohos.permission.READ_MEDIA

Allows an application to read media files from the user's external storage.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 7

**Deprecated from**: 22

**Substitute**:

See the [alternative solution of the **Files** permission group](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-group-list#filesdeprecated).

#### ohos.permission.WRITE_MEDIA

Allows an application to read media files from and write media files into the user's external storage.

**Permission level**: normal

**Authorization mode**: user_grant

**Valid since**: 7

**Deprecated from**: 22

**Substitute**:

See the [alternative solution of the **Files** permission group](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-group-list#filesdeprecated).
