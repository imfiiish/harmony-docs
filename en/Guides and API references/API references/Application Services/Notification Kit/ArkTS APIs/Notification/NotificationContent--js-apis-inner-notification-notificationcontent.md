---
title: "NotificationContent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationcontent
fileName: js-apis-inner-notification-notificationcontent
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > Notification"
updated: "2026-12-02 11:55:13"
---
# NotificationContent

**NotificationContent** defines the content structure of a notification and provides APIs for describing multiple notification content types. When an application needs to publish a notification, it can select the corresponding content type interface to construct the [notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content) based on the display requirements of the notification (such as basic text, long text, multi-line text, picture, and live view).

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### NotificationContent

[Notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content).

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| notificationContentType11+ | [notificationManager.ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#contenttype) | No | Yes | [Content type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#content-type) of the notification, which specifies the content layout type of the notification and determines the display style of the notification in the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center). It must be used together with the notification content object of the corresponding type. For example, when it is set to **NOTIFICATION_CONTENT_BASIC_TEXT**, the **normal** field must also be filled in. |
| normal | [NotificationBasicContent](#notificationbasiccontent) | No | Yes | Basic notification content. This parameter is used when **notificationContentType** is **NOTIFICATION_CONTENT_BASIC_TEXT**. The notification displays the title and body in a basic text style. |
| longText | [NotificationLongTextContent](#notificationlongtextcontent) | No | Yes | Long text notification content. This parameter is used when **notificationContentType** is **NOTIFICATION_CONTENT_LONG_TEXT**. The complete long text content can be displayed after the notification is expanded. |
| multiLine | [NotificationMultiLineContent](#notificationmultilinecontent) | No | Yes | Multi-line notification content. This parameter is used when **notificationContentType** is **NOTIFICATION_CONTENT_MULTILINE**. The notification is displayed in a multi-line list style after expansion. |
| picture | [NotificationPictureContent](#notificationpicturecontent) | No | Yes | Picture notification content. This parameter is used when **notificationContentType** is **NOTIFICATION_CONTENT_PICTURE**. The picture can be displayed after the notification is expanded. |
| systemLiveView11+ | [NotificationSystemLiveViewContent](#notificationsystemliveviewcontent) | No | Yes | [System live view](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#system-live-view) type notification content. Third-party applications cannot directly create this type of notification. After the system agent creates a system live view type notification, a third-party application can publish a notification with the same ID to update the specified content. |
| contentType(deprecated) | [notification.ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification#contenttype) | No | Yes | Notification content type. This attribute is supported since API version 7 and deprecated since API version 11. You are advised to use **notificationContentType** instead. |

#### NotificationBasicContent

Describes the basic text notification, which is used to display the title and body content. It serves as the basic content structure for other notification types. Other notification types (such as long text, multi-line text, picture, and live view) inherit this API and extend their own specific fields on this basis.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | No | Notification title, displayed at the top of the notification. It cannot be an empty string. The size must not exceed 1024 bytes; any excess will be truncated. |
| text | string | No | No | Notification body content, displayed below the title. It cannot be an empty string. The size must not exceed 3072 bytes; any excess will be truncated. |
| additionalText | string | No | Yes | Additional content of the notification, which supplements the [notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content) and is not displayed in the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center). This parameter is left empty by default. The size must not exceed 3072 bytes; any excess will be truncated. |
| lockscreenPicture12+ | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | Yes | Picture displayed on the lock screen. This parameter is left empty by default. Currently, only the live view notification is supported. The total number of icon pixel bytes cannot exceed 192 KB (which is obtained through [getPixelBytesNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#getpixelbytesnumber7)). The recommended icon size is 128 × 128 pixels. The display effect depends on the device capability and notification center UI style. |

#### NotificationLongTextContent

Describes the long text notification. This API is inherited from [NotificationBasicContent](#notificationbasiccontent).

- When this type of notification forms a [grouped notification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#group-notification) with other notifications, the display effect of this notification type is collapsed by default, and the displayed title and body are the title and text in the [basic text](#notificationbasiccontent) inherited by this type.
  When this type of notification is displayed individually without forming a grouped notification with other notifications, the display effect of this notification type is expanded by default, the displayed title is the expanded title expandedTitle, and the displayed body is the long text longText.
- When the user clicks a notification in grouped display to view the details of each notification, the display effect of this notification changes to the expanded state.
- The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| expandedTitle | string | No | No | Title when the notification is expanded. It cannot be an empty string. The size must not exceed 1024 bytes; any excess will be truncated. |
| longText | string | No | No | Full long text content displayed after the notification is expanded. It cannot be an empty string. The size must not exceed 3072 bytes; any excess will be truncated. |
| briefText | string | No | No | Notification summary, which is a summary of the [notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content) and is not displayed in the notification center. It cannot be an empty string. The size must not exceed 1024 bytes; any excess will be truncated. |

#### NotificationMultiLineContent

Describes the multi-line text notification. This API is inherited from [NotificationBasicContent](#notificationbasiccontent).

- When this type of notification forms a [grouped notification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#group-notification) with other notifications, the display effect of this notification type is collapsed by default, and the displayed title and body are the title and text in the [basic text](#notificationbasiccontent) inherited by this type.
  When this type of notification is displayed individually without forming a grouped notification with other notifications, the display effect of this notification type is expanded by default, the displayed title is the expanded title longTitle, and the multi-line text content lines is displayed as the body in multiple lines.
- When the user clicks a notification in grouped display to view the details of each notification, the display effect of this notification changes to the expanded state.
- The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| longTitle | string | No | No | Title when the notification is expanded. It cannot be an empty string. The size must not exceed 1024 bytes; any excess will be truncated. |
| lines | Array<string> | No | No | List of multi-line text displayed after the notification is expanded. Each line is displayed as an independent entry and supports up to three lines. Each line size must not exceed 1024 bytes; any excess will be truncated. |
| briefText | string | No | No | Notification summary, which is a summary of the [notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content) and is not displayed in the notification center. It must not be an empty string. The size must not exceed 1024 bytes; any excess will be truncated. |

#### NotificationPictureContent

Describes the picture-attached notification. This API is inherited from [NotificationBasicContent](#notificationbasiccontent).

- When this type of notification forms a [grouped notification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#group-notification) with other notifications, the display effect of this notification type is collapsed by default, and the displayed title and body are the title and text in the [basic text](#notificationbasiccontent) inherited by this type.
  When this type of notification is displayed individually without forming a grouped notification with other notifications, the display effect of this notification type is expanded by default, the displayed title is the expanded title expandedTitle, and the displayed body is the text in the basic text inherited by this type and the picture content picture of this type.
- When the user clicks a notification in grouped display to view the details of each notification, the display effect of this notification changes to the expanded state.
- The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| expandedTitle | string | No | No | Title when the notification is expanded. It cannot be an empty string. The size must not exceed 1024 bytes; any excess will be truncated. |
| picture | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Right icon displayed after notification expansion. The icon's total pixel data must not exceed 2 MB (measured using [getPixelBytesNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#getpixelbytesnumber7)). |
| briefText | string | No | No | Notification summary of the [notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content). It is not displayed in the notification center. It must not be an empty string. The size must not exceed 1024 bytes; any excess will be truncated. |

#### NotificationSystemLiveViewContent

Describes the [system live view](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#system-live-view) [notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content), which is used to display real-time status information in the live view. Third-party applications cannot directly create this type of notification. After the system agent creates a system live view type notification, a third-party application can publish a notification with the same ID to update the specified content. This API is inherited from [NotificationBasicContent](#notificationbasiccontent).

The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| typeCode11+ | number | No | No | Type identifier for marking the caller's service type, which is used to distinguish different live view service scenarios. |
| capsule11+ | [NotificationCapsule](#notificationcapsule11) | No | Yes | Capsule of the [live view notification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#live-view-notification). This parameter is left empty by default. |
| button11+ | [NotificationButton](#notificationbutton11) | No | Yes | Button in the live view notification. This parameter is left empty by default. |
| time11+ | [NotificationTime](#notificationtime11) | No | Yes | Time of the live view notification. This parameter is left empty by default. |
| progress11+ | [NotificationProgress](#notificationprogress11) | No | Yes | Progress of the live view notification. This parameter is left empty by default. |

#### NotificationCapsule11+

Describes the [notification capsule](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-capsule), which is used to display the capsule form in the live view.

The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | Yes | Capsule title. The size does not exceed 202 bytes, and the excess part will be truncated. The value defaults to empty. |
| icon | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | Yes | Capsule icon. The icon's total pixel data must not exceed 192 KB (measured using [getPixelBytesNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#getpixelbytesnumber7)). It is recommended that the icon pixel dimensions be 128 × 128. |
| backgroundColor | string | No | Yes | Capsule background color. Colors in rgb, rgba, or argb format are supported. Example of rgb format color: **#ffffff**, **rgb(255, 100, 255)**. Example of rgba format color: **rgba(255, 100, 255, 0.5)**. Example of argb format color: **#ff000000**. The size does not exceed 202 bytes, and the excess part will be truncated. The value defaults to empty. |

#### NotificationButton11+

Describes the [notification button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-button), which is used to display an interactive button in the live view.

The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| names | Array<string> | No | Yes | List of button names. Each name corresponds to the text displayed on a notification button. A maximum of 3 buttons is supported. The size of each name must not exceed 202 bytes; any excess will be truncated. |
| icons | Array<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | No | Yes | List of button icons, corresponding one-to-one with **names**, with each icon displayed on its corresponding button. A maximum of 3 icons is supported. The icon's total pixel data must not exceed 192 KB (measured using [getPixelBytesNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#getpixelbytesnumber7)). It is recommended that the icon pixel dimensions be 128 × 128. The value defaults to empty. This parameter is mutually exclusive with **iconsResource**; only one of them can be used. |
| iconsResource12+ | Array<[Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource)> | No | Yes | List of button icon resources, corresponding one-to-one with **names** via Resource references. A maximum of 3 resources is supported. The value defaults to empty. This parameter is mutually exclusive with **icons**; only one of them can be used. |

#### NotificationTime11+

Describes the notification timing information.

The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| initialTime | number | No | Yes | Initial time for the timer, which is used to set the starting point of the timer in the live view. The default value is **0**. Unit: ms. |
| isCountDown | boolean | No | Yes | Whether it is countdown mode. The default value is **false**. - **true**: The time is displayed decreasingly from **initialTime**. - **false**: The time is displayed increasingly from **initialTime**.. |
| isPaused | boolean | No | Yes | Whether the timer is paused. The default value is **false**. - **true**: The timer is paused at the current value. - **false**: The timer runs normally. |
| isInTitle | boolean | No | Yes | Whether the time information is displayed in the notification title. The default value is **false**. - **true**: The timer information will be embedded in the title area. - **false**: The timer information is displayed in a separate area. |

**Example**:

```
// The notification counts down from three seconds and the time is displayed in the title.
time: {
    initialTime: 3000,
    isCountDown: true,
    isPaused: false,
    isInTitle: true,
}
```

#### NotificationProgress11+

Describes the [notification progress](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-progress), which is used to display progress bar information in the live view.

The actual display effect depends on the device capability and the [notification center](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-center) UI style.

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| maxValue | number | No | Yes | Maximum progress value. |
| currentValue | number | No | Yes | Current progress value. |
| isPercentage | boolean | No | Yes | Whether to display the progress as a percentage. The value defaults to **false**. - **true**: The progress is displayed as a percentage. - **false**: The progress is displayed as an absolute value. |
