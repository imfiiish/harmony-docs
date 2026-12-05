---
title: "Configuring Starting Window Resources"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/launch-page-resource-config
fileName: launch-page-resource-config
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Configuring and Using the Application Starting Window"
updated: "2026-12-02 11:50:46"
---
# Configuring Starting Window Resources

The configuration of starting window resources is similar to other resource configurations. You can classify the resources and configure them for different scenarios. Normally, this approach is used when you configure the starting window content for dark mode or different device types.

#### Configuring the Starting Window for Dark Mode

- Before API version 20, the dark and light mode of the starting window follows the system's color scheme only.
- From API version 20 onwards, for UIAbility components started within the same process as the application, you can use startWindowColorModeType in Configuring an Enhanced Starting Window to configure the dark and light mode of the starting window to follow the application's color scheme. If not configured, the dark and light mode of the starting window follows the system's color scheme.

The following uses the background color configuration of the [enhanced starting window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/launch-page-config#configuring-an-enhanced-starting-window) as an example. In the default UIAbility template, the value of **startWindowBackgroundColor** is **$color:start_window_background**. You can configure the color in the **resources** directory in the following way so that the color setting takes effect for dark mode. The configuration of other fields is the same as that of the background color. You can configure the resources corresponding to the field in the **resources** directory.

1. Modify the color value of **start_window_background** in the **resources/base/element/color.json** file to set the default background color of the starting window in normal mode. Example:
  ```
  {
    "color": [
      {
        "name": "start_window_background",
        "value": "#FFFFFFFF"
      }
    ]
  }
  ```
2. Modify the color value of **start_window_background** to **#FF000000** in the **resources/dark/element/color.json** file to set the default background color of the starting window in dark mode. Example:
  ```
  {
    "color": [
      {
        "name": "start_window_background",
        "value": "#FF000000"
      }
    ]
  }
  ```

#### Configuring the Starting Window for Different Devices

Similar to dark mode, you can create resource directories such as **car** and **tablet** in the **resources** directory and configure different starting window content for these devices. For details, see [Creating a Resource Directory and Resource File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#creating-a-resource-directory-and-resource-file).

If no resource file is configured for the starting window field in a specific scenario, the resource file in the **base** directory is used by default.
