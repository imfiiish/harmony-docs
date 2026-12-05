---
title: "Standby Screen Widgets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-ui-standby-form-development
fileName: arkui-ui-standby-form-development
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development"
updated: "2026-12-02 11:51:16"
---
# Standby Screen Widgets

Starting from API version 23, Form Kit supports displaying widgets on the device's standby screen, which is displayed when the device is charging, locked, and placed in landscape orientation. Standby screen widgets can display important information, such as weather and calendar information, and can be customized by users to provide a personalized experience even when the device is in standby mode.

This document describes how to use standby screen widgets, their constraints, and how to develop them.

The standby screen uses dark mode by default and does not follow the system color mode.

#### Highlights

- Enriches the standby display with personalized and visually appealing content, providing a personalized experience across different scenarios.
- Provides useful information for different scenarios. For example, users can view schedules and to-dos while working to improve productivity, or use the device as a desk clock while studying.

#### Constraints

1. Standby screen widgets support only the 2 x 2 dimension.
2. You are advised not to display users' private or sensitive information on standby screen widgets.
3. Standby screen widgets must comply with specific UX design specifications.
4. Standby screen widgets are supported only on certain Phone models.

#### Enabling Standby Screen

Standby screen is enabled by default. To configure this feature, go to Settings > Home screen & style > SideShow.

#### How to Use

Standby screen supports widget display and editing, including adding and removing widgets. The procedure is as follows:

1. **Access the standby screen.** Connect the device to a charger or enable **Display when not charging**, lock the device in landscape orientation, and place it steadily at an angle of 45° to 90° to the surface. For a foldable device, switch to the outer screen. Foldable devices also support display in tent mode.
2. **Access the standby screen editing screen.** Touch and hold the standby screen or pinch with two fingers to enter the editing screen.
3. **Access the standby screen widget center.** On the standby screen editing screen, swipe up to the bottom of the list on the left or right, and tap **+** to open the widget management page.
4. **Access the standby screen widget management page.** In the standby screen widget center, tap **Suggestions** to view recommended widgets, or tap an app in the app list to display its widgets.
5. **Add a widget.** On the standby screen widget management page, select a widget and tap **Add** to add it to the standby screen.
6. **Remove a widget.** Access the standby screen editing screen and tap **–** in the upper-right corner of the widget to remove it.

#### Preparations

#### Applying for the Open Capability

Standby screen widgets are displayed on the device's standby screen. To protect data privacy and security, developers must apply for the capability before releasing an app.

Therefore, [manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) must be used when debugging or releasing the app. When [applying for a profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) for manual signing, [create a HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506) and follow the instructions below to enable the capability for the app.

1. Sign in to AppGallery Connect and click **Development and services**.
2. Find your target project in the project list and click the desired app or atomic service.
3. On the open capability management screen, click the button corresponding to the widget.
4. In the **New request** window that is displayed, enter the request information and click **Submit**.
  **Application reason**: Mandatory. Provide an app introduction, usage scenarios, and the purpose of the application. The content cannot exceed 512 characters.
  **Attachment**: Optional. You can provide materials explaining the widget UI design. Only one attachment of up to 500 MB can be uploaded. Text files, spreadsheets, images, videos, and compressed files are supported.
5. Return to the open capabilities management page. The original **Apply** button is grayed out, and the switch for the standby screen widget capability is selected.
  The standby screen capability is now enabled for your app.

#### How to Develop

The following example shows how to display a standby screen widget.

1. [Create a widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation).
2. Configure the widget for display on the standby screen.
  If the widget does not need to be displayed on the standby screen, set isSupported to false. If the widget complies with the UX specifications for standby screen widgets, set isAdapted to true. The system then removes backgroundImage from the widget layout components. If the widget involves private or sensitive information, set isPrivacySensitive to true. A mask is applied when the user adds the widget to the standby screen. For details, see [Fields in Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file). For details, see [Fields in Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file).

```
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
        ],
        "standby": {
          "isSupported": true,
          "isAdapted": true,
          "isPrivacySensitive": false
        }
      }
    ]
  }
```
