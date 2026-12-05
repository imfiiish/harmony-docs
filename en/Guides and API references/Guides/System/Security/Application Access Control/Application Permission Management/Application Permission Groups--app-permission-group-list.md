---
title: "Application Permission Groups"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-group-list
fileName: app-permission-group-list
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management"
updated: "2026-12-02 11:53:14"
---
# Application Permission Groups

#### Usage Guidelines

- It will be helpful if you understand [permission groups and permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#permission-groups-and-permissions) before requesting permission groups for your application.
- It helps minimize the number of dialogs that are presented to the user when an application requests closely related permissions. The user simply needs to grant the permissions all at once, except for the Location, Contacts, and Calendar permission groups.
  The following uses the Location and Camera permission groups as an example.
  - When an application requests only the ohos.permission.APPROXIMATELY_LOCATION permission (belonging to the Location permission group), a dialog containing only the requested permission will be displayed to request user authorization.
  - When an application requests the ohos.permission.APPROXIMATELY_LOCATION and ohos.permission.LOCATION permissions (belonging to the Location permission group), a dialog containing only the requested permissions will be displayed to request user authorization.
  - When an application requests ohos.permission.APPROXIMATELY_LOCATION (belonging to the Location permission group) and ohos.permission.CAMERA (belonging to the Camera permission group), two dialog boxes will be displayed to request the location and camera permissions, respectively.
- The following lists the permission groups supported by the system. For details about the meaning of each permission, see [the permission list](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user).

#### Location

- [ohos.permission.LOCATION_IN_BACKGROUND](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionlocation_in_background)
- [ohos.permission.LOCATION](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionlocation)
- [ohos.permission.APPROXIMATELY_LOCATION](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionapproximately_location)

#### Camera

- ohos.permission.CAMERA

#### Microphone

- ohos.permission.MICROPHONE

#### Contacts

- [ohos.permission.READ_CONTACTS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_contacts)
- [ohos.permission.WRITE_CONTACTS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionwrite_contacts)

#### Calendar

- [ohos.permission.READ_CALENDAR](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionread_calendar)
- [ohos.permission.WRITE_CALENDAR](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionwrite_calendar)
- [ohos.permission.READ_WHOLE_CALENDAR](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_whole_calendar)
- [ohos.permission.WRITE_WHOLE_CALENDAR](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionwrite_whole_calendar)

#### Workout Data

This permission is not available to 2-in-1 device applications because such devices do not have related sensors.

- ohos.permission.ACTIVITY_MOTION

#### Body Sensors

This permission is available only to wearable device applications.

- ohos.permission.READ_HEALTH_DATA

#### Images and Videos

- [ohos.permission.WRITE_IMAGEVIDEO](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionwrite_imagevideo)
- [ohos.permission.READ_IMAGEVIDEO](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_imagevideo)
- [ohos.permission.MEDIA_LOCATION](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionmedia_location)

Both the ohos.permission.READ_IMAGEVIDEO and ohos.permission.MEDIA_LOCATION permissions are used to read images. When both permissions are requested, the system (including the permission request dialog box and permission settings screen) displays only the reason (specified by the reason field) for requesting the ohos.permission.READ_IMAGEVIDEO permission.

When requesting both permissions, you are advised to describe the application scenario after obtaining the ohos.permission .MEDIA_LOCATION permission in the **reason** field of the ohos.permission .READ_IMAGEVIDEO permission.

#### Music and Audio

- [ohos.permission.WRITE_AUDIO](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionwrite_audio)
- [ohos.permission.READ_AUDIO](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_audio)

#### Activity Tracking

When applying for this permission, whether a dialog box is displayed to request authorization from the user depends on whether the application is required to request activity tracking.

- If not, the system does not display a dialog box when an application requests a permission. The application permission is granted by default.
- If yes, the system will display a dialog box when an application requests permissions. The application can be granted permissions only after the user confirms the request.

You can check whether the application is required to request association on the **Settings** > **Privacy & security** > **Activity linking** screen.

- ohos.permission.APP_TRACKING_CONSENT

#### Device Discovery and Connection

Since API version 13, the original Bluetooth, NearLink, and multi-device collaboration permission groups are no longer used. Related permissions will be granted and operated through the device discovery and connection permission group.

- ohos.permission.ACCESS_BLUETOOTH
- ohos.permission.ACCESS_NEARLINK
- ohos.permission.DISTRIBUTED_DATASYNC

#### Clipboard

- ohos.permission.READ_PASTEBOARD

#### Screenshots

- ohos.permission.CUSTOM_SCREEN_CAPTURE

#### Directory

The permissions are available only to 2-in-1 device applications.

- [ohos.permission.READ_WRITE_DOWNLOAD_DIRECTORY](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionread_write_download_directory)
- [ohos.permission.READ_WRITE_DESKTOP_DIRECTORY](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_write_desktop_directory)
- [ohos.permission.READ_WRITE_DOCUMENTS_DIRECTORY](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionread_write_documents_directory)

#### Files(deprecated)

Since API version 9, alternatives are supported.

- ohos.permission.READ_MEDIA
- ohos.permission.WRITE_MEDIA

**Alternative solution**:

- To read or write images/videos in the media library:
  - Recommended solution (no permission required): Use Picker to read images and videos from the media library. Use the Save button/Authorization dialog box to save images and videos from the media library.
  - Request the restricted permission ohos.permission.READ_IMAGEVIDEO or ohos.permission.WRITE_IMAGEVIDEO.
- To read and write audio clips in the media library:
  Request the restricted permission [ohos.permission.READ_AUDIO](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_audio) or [ohos.permission.WRITE_AUDIO](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionwrite_audio).
- Read files in the file manager.
  Use the file Picker to read documents in **Files**. For details, see [Selecting Documents](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/select-user-file#selecting-documents) and [Saving Documents](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/save-user-file#saving-documents).
