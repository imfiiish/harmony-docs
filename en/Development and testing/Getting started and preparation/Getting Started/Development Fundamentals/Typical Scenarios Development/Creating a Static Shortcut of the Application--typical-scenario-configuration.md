---
title: "Creating a Static Shortcut of the Application"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typical-scenario-configuration
fileName: typical-scenario-configuration
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Typical Scenarios Development"
updated: "2026-12-02 11:47:02"
---
# Creating a Static Shortcut of the Application

With applications getting more feature-packed, it becomes tougher for users to find and use specific features. To make things smoother, you can create home screen shortcuts for popular features in your application, allowing for quick application launch and direct access to these features. Typical feature shortcuts include "Quick Photo" in camera applications, "Create Note" in note applications, and frequently used location navigation in map applications. All of these shortcuts enable users to quickly access specific feature pages, greatly improving operation efficiency and making users more reliant on the application. You can also create shortcuts to meet personalized workflow and preference needs. For details about how to configure shortcuts, see [How to Configure](#how-to-configure). For details about shortcut management, see [shortcutManager Module](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-shortcutmanager).

#### When to Use

This topic uses navigation as an example. When using a map application for navigation, users tend to search for a destination and then start navigation. To make this process more efficient and user-friendly, you can add navigation shortcuts for regular destinations like company or home for the map application. With these shortcuts, users can quickly start navigation by long pressing the application. For details, see [Home Screen Shortcuts](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-desktop-shortcuts).

A maximum of four shortcuts can be displayed on the desktop.

#### How to Configure

The following describes how to configure a static shortcut in a project.

1. Add the following content to the **entry/src/main/resources/base/element/string.json** file:
  ```
  {
    "string": [
      {
        "name": "share",
        "value": "Share"
      },
      {
        "name": "add",
        "value": "Favorites"
      }
    ]
  }
  ```
2. Configure the shortcut file.
  Add the [shortcut configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#shortcuts), for example, **shortcuts_config.json**, to the **/resources/base/profile/** directory of the module.
  ```
  {
    "shortcuts": [
     {
        "shortcutId": "id_test1",
        "label": "$string:add",
        "icon": "$media:add_icon",
        "wants": [
          {
            "bundleName": "com.ohos.hello",
            "moduleName": "entry",
            "abilityName": "EntryAbility1",
            "parameters": {
              "testKey": "testValue"
            }
          }
        ]
      },
      {
        "shortcutId": "id_test2",
        "label": "$string:share",
        "icon": "$media:share_icon",
        "wants": [
          {
            "bundleName": "com.ohos.hello",
            "moduleName": "entry",
            "abilityName": "EntryAbility",
            "parameters": {
              "testKey": "testValue"
            }
          }
        ]
      }
    ]
  }
  ```
3. Configure **metadata** in the **module.json5** file of the application, which points to the shortcut file.
  ```
  {
    "module": {
      // ...
      "abilities": [
        {
          "name": "EntryAbility",
          "srcEntry": "./ets/entryability/EntryAbility.ets",
          "metadata": [
            {
              "name": "ohos.ability.shortcuts",  // Configure a shortcut. The value is fixed at ohos.ability.shortcuts.
              "resource": "$profile:shortcuts_config"  // Specify the resources of the shortcuts.
            }
          ],
          // ...
        }
      ],
      // ...
    },
  }
  ```

After installing the application, long press the icon on the home screen. The shortcuts (**Favorites** and **Share**) configured by you are displayed above the application icon. Tap a label to start the corresponding component. The following figure shows a static shortcut of an application displayed on the home screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/K6__MlliTi2mV3WJvmeEpw/en-us_image_0000002800268554.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F0202AC4DA09CE8DFF13BF11524A4B0EFC4F47396C80B7CDE36BD6ACF5445C8)

#### Hiding Shortcuts

You can use the [setShortcutVisibleForSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-shortcutmanager#shortcutmanagersetshortcutvisibleforself) API to hide or display shortcuts.
