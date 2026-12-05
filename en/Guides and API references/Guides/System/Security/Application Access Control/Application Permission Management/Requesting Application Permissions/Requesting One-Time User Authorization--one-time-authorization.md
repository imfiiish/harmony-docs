---
title: "Requesting One-Time User Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/one-time-authorization
fileName: one-time-authorization
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > Requesting Application Permissions"
updated: "2026-12-02 11:53:29"
---
# Requesting One-Time User Authorization

To comply with the minimum authorization principle and protect user data against unauthorized access from applications and abuse, the **Allow this time only** option is added to the user authorization dialog box for certain sensitive permissions.

During development, simply call requestPermissionsFromUser()[Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization) without any additional configurations. The system displays a dialog box based on the [supported permissions](#supported-permissions).

The following figure shows an example of the user authorization dialog box.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/Ox2-nOoFTv6tUe4p0ZU-Lg/en-us_image_0000002828669593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=F35EE323B6883513D0E6A495E1B3FD06551F29EEA337F86DBCCE561EA23852EA)

In addition, users can modify the authorization in **Settings**. Path: **Settings** > **Privacy** > **Permission manager** > **Apps** > Target application > **Location**

#### Supported Permissions

Currently, the **Allow this time only** option is available only for the following permissions. When an application requests any of these permissions, the user authorization dialog box displayed contains the **Allow this time only** option, and permission settings dialog box contains the **Ask each time** option.

- Clipboard: "ohos.permission.READ_PASTEBOARD"
- ohos.permission.APPROXIMATELY_LOCATION
- ohos.permission.LOCATION
- ohos.permission.LOCATION_IN_BACKGROUND

#### Constraints

- When the user selects **Allow this time only**, the permission is authorized to the application temporarily.
  - The temporary permission remains valid as long as the application is running in the foreground, the application widget is [visible on the home screen](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-lifecycle), or the application has a [continuous task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task) (currently, only the location task is supported) in the background.
    In other cases, the permission will be revoked after a 10-second timer has expired. If the application needs the permission again, you need to request the permission.
  - When the application switches to the background, a 10-second timer starts. If the application widget is visible or a continuous task is set during this period, the timer stops.
    When the application widget is invisible on the home screen or the continuous task is complete, the timer starts again. The temporary permission will be revoked when the timer has expired.
    As shown in the following figure, the Celia Suggestions widget is displayed in the visible state.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/CHHTxaLVQXOsoOHmbVw3Xw/en-us_image_0000002800269710.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=81ED2071D3E77D40CC2CDFA6CE5900A624A32FD66502C74874E89E464CF2B3C6)
- If the user selects **Ask each time** in the permission settings, the ohos.permission.LOCATION and ohos.permission.APPROXIMATELY_LOCATION permissions will be granted to the application temporarily. The permissions will be revoked in the same way as described above.
