---
title: "ArkTS Lock Screen Widget"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-lockscreen-form-development
fileName: arkts-ui-lockscreen-form-development
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development"
updated: "2026-12-02 11:51:11"
---
# ArkTS Lock Screen Widget

Since API version 18, Form Kit provides the capability of displaying widgets on the lock screen to present critical information or shortcut operations. Users can access key information or use common features without unlocking the device. Lock screen widgets are typically used to show information such as weather and clocks, and support customization.

This section outlines how to use lock screen widgets, details their constraints, and provides development guidelines.

#### Features

- Information at fingertips: view application information on the lock screen without unlocking the device, driving application engagement and repeat visits.
- One-tap access: instantly access application functionalities via shortcuts, enhancing operational efficiency.

#### How to Use

You can add, delete, and rearrange widgets on the lock screen. Follow these steps:

1. Pinch the lock screen with two fingers to enter the editing mode. Four widget slots will appear. The lock screen supports only 1 x 1 and 1 x 2 widgets: a 1 x 1 widget occupies one slot, while a 1 x 2 widget requires two consecutive slots.
2. Tap any widget slot on the lock screen to access the widget management menu.
3. Choose a widget (such as Health or Clock) to add it to the lock screen.
4. In the editing mode, tap the minus sign in the upper-right corner of any widget to delete it.

#### Constraints

- Device: This feature is only supported on smartphones and tablets.
- UI:

1. The lock screen supports only 1 x 1 and 1 x 2 widgets.
2. It is not recommended that lock screen widgets display sensitive user data. For details about the UI restrictions, see [Widget Content Design](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-service-widget-0000002087671904#section248mcpsimp).

#### Development Procedure

Once a widget is created, configure it and integrate its open capabilities. The rest of the development process is consistent with that of regular widgets, and the specific steps are as follows.

#### Configuring the Widget

Configure the **renderingMode** and **supportDimensions** fields in the **form_config.json** configuration file. The renderingMode field can only be set to singleColor or autoColor, and the value of the supportDimensions field must contain 1*1 or 1*2. For details, see [Fields in Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file). The method of configuring the renderingMode field is changed in API version 18 and later versions.

```
// In API version 18 and later versions, the renderingMode field is configured as follows:
// entry/src/main/resources/base/profile/form_config.json
{
  "forms": [
    {
      "name": "widget",
      "displayName": "$string:widget_display_name",
      "description": "$string:widget_desc",
      "src": "./ets/widget/pages/WidgetCard.ets",
      "uiSyntax": "arkts",
      "isDynamic": true,
      "isDefault": true,
      "updateEnabled": false,
      "scheduledUpdateTime": "10:30",
      "renderingMode": "autoColor",
      "updateDuration": 1,
      "defaultDimension": "1*2",
      "supportDimensions": [
        "1*2",
        "2*2"
      ]
    }
  ]
}
```

```
// In versions earlier than API version 18, the renderingMode field is configured as follows. The value 0 indicates autoColor, the value 1 indicates fullColor, and the value 2 indicates singleColor.
// entry/src/main/resources/base/profile/form_config.json
{
  "forms": [
    {
      "name": "widget",
      "displayName": "$string:widget_display_name",
      "description": "$string:widget_desc",
      "src": "./ets/widget/pages/WidgetCard.ets",
      "uiSyntax": "arkts",
      "isDynamic": true,
      "isDefault": true,
      "updateEnabled": false,
      "scheduledUpdateTime": "10:30",
      "updateDuration": 1,
      "defaultDimension": "1*2",
      "supportDimensions": [
        "1*2",
        "2*2"
      ],
      "metadata": [
        {
          "name": "renderingMode",
          "value": "2"
        }
      ]
    }
  ]
}
```

#### Requesting the Open Capability

To ensure data privacy and security, you need to request the open capability of lock screen widgets.

Therefore, when debugging or releasing an app, you must use [sign manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) and [create a HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506) when [requesting a profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278). When creating an app, refer to the following guide to grant the app access to the open capability.

1. On the **Open capability** page, tap the request button corresponding to the lock screen widget.
2. In the **New request** window that is displayed, enter the request information and click **Submit**. **Request reason**: Mandatory. The value contains a maximum of 256 characters. **Attachment**: Optional. Only one attachment can be uploaded. The size cannot exceed 500 MB. An attachment can be a Word file, Excel file, image, video, or compressed package.
3. Return to the **Open capability** page. The original **Request** button changes to **Requesting**. You will receive the request result in one to three working days.
4. After the request is approved, the interaction center will send a notification to you, and **Requesting** will change to a dimmed **Request** button.
5. After the capability is approved, toggle on the widget switch and tap **Save** in the upper-right corner. Your application has successfully integrated the open capabilities.
