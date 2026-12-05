---
title: "Configuring the Application Starting Window"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/launch-page-config
fileName: launch-page-config
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Configuring and Using the Application Starting Window"
updated: "2026-12-02 11:50:34"
---
# Configuring the Application Starting Window

#### Classification and Implementation of Starting Windows

Starting windows are divided into two categories: simple starting windows and enhanced starting windows. You can configure starting window resources through the [abilities tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) in the **module.json5** file. The following table describes the involved fields.

| Field | Type | Optional | Description |
| --- | --- | --- | --- |
| startWindowIcon | string | No | Index of the simple starting window icon resource file for the current UIAbility component. The value is a string of no more than 255 bytes. This icon resource is displayed centered at its actual size on the starting window. This field becomes invalid when **startWindow** is configured. |
| startWindowBackground | string | No | Index of the simple starting window background color resource file for the current UIAbility component. The value is a string of no more than 255 bytes. Considering the display effect of the starting window in various scenarios and the continuity of system animations, using a transparent color is not recommended. This field becomes invalid when **startWindow** is configured. |
| startWindow | string | Yes | Index of the enhanced starting window configuration resource JSON file for the current UIAbility component. The value is a string of no more than 255 bytes. Points to a secondary configuration JSON file. When the application needs to configure an enhanced starting window, fill in this field to provide richer starting window resource configuration items. Since API version 19, the **startWindow** field can be used to configure an enhanced starting window. |

#### Configuring a Simple Starting Window

A simple starting window is mandatory for every UIAbility. You can set the **startWindowIcon** and **startWindowBackground** fields in the [abilities tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) of the **module.json5** file to configure a simple starting window.

- **startWindowIcon** is used to display the application icon, which is not scaled with the window size. You should avoid configuring **startWindowIcon** tailored to the full-screen size of a single device, as this can lead to improper display on devices of other sizes.
- For details about full-screen resource display, see [Configuring an Enhanced Starting Window](#configuring-an-enhanced-starting-window).

In the created UIAbility template, the default configuration for the simple starting window fields is as follows:

```
"startWindowIcon": "$media:startIcon",
"startWindowBackground": "$color:start_window_background",
```

The following figure shows the default starting window.

**Figure 1** Default starting window

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/OZeW973gRzmjGCymcSP12w/en-us_image_0000002800269530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAF59632F940E00C57BD882108F0B6055481388C26952C26F4504A98E5311BB5)

You can customize the icon and color resources as required.

#### Configuring an Enhanced Starting Window

Since API version 19, the **startWindow** field can be used to configure an enhanced starting window.

The **startWindow** field provides enhanced capabilities for configuring starting windows with more complex elements. In addition, the corresponding resources can be scaled based on the window size, which facilitates multi-device deployment with a set of code.

- The creation of the application process includes decoding of the starting window image resources. Therefore, using images with appropriate resolution is key to reduce the application startup latency. If you have high requirements on the startup experience, you are advised to use image resources with a resolution of no more than 256*256.
- The image resources on the starting window support the same file formats as the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) component. To ensure decoding performance and display quality, you are advised to use JPG or PNG images.

1. In the created UIAbility template, add the **startWindow** field to point to a level-2 JSON file to enable enhanced configuration for the starting window.
  You are advised to create a JSON file named **start_window.json** and place it in the **resources/base/profile** directory. In this case, configure the following field in the **abilities** tag of the **module.json5** file:
  ```
  "startWindow": "$profile:start_window",
  ```
2. Configure the fields in the level-2 JSON file. The starting window resources are mainly displayed in the upper and lower areas on the screen. If the resources for the corresponding areas are not configured, they will be left blank, and the positions and sizes of other areas will not be affected.
  The following describes the fields that can be configured and shows the final effect of the enhanced starting window.
  | Field | Type | Optional | Description |
  | --- | --- | --- | --- |
  | startWindowType | string | Yes | Display mode of the starting window for the current UIAbility component. Currently only supported in free windows mode on PC/2-in-1 devices or tablets. The values are as follows: - **"REQUIRED_SHOW"**: Force display of the starting window. This is not affected by the [Ability management service (that is, hideStartWindow field in StartOptions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-startoptions#startoptions). - **"REQUIRED_HIDE"**: Force hiding of the starting window. This is not affected by the [Ability management service (that is, hideStartWindow field in StartOptions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-startoptions#startoptions). - **"OPTIONAL_SHOW"**: Optional display. The default behavior is to display the starting window. If the [Ability management service (that is, the hideStartWindow field in StartOptions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-startoptions#startoptions) is set to hide the starting window, the starting window will be hidden. - If this field is not configured, the default value is **"REQUIRED_SHOW"**, meaning the starting window is forcibly displayed. This field is supported since API version 20. |
  | startWindowAppIcon | string | Yes | Index of the icon resource file for the enhanced starting window of the current UIAbility component. The value is a string of no more than 255 bytes. Displayed in the upper part of the window. The resource is scaled by the system to fit fully within the display area while maintaining the aspect ratio. The size of the icon resource display area is selected by the system based on the window size, with possible values of 128 vp*128 vp, 192 vp*192 vp, or 256 vp*256 vp. When configured together with the illustration resource **startWindowIllustration**, only the icon resource is displayed. This field is supported since API version 19. |
  | startWindowIllustration | string | Yes | Index of the illustration resource file for the enhanced starting window of the current UIAbility component. The value is a string of no more than 255 bytes. Displayed in the upper part of the window. If the resource dimensions exceed the display area, the system scales it down while maintaining the aspect ratio so that the resource fits fully within the display area; otherwise, its dimensions remain unchanged. The aspect ratio of the illustration resource display area is 1. When configured together with the icon resource **startWindowAppIcon**, only the icon resource is displayed. This field is supported since API version 19. |
  | startWindowBrandingImage | string | Yes | Index of the branding image resource file for the enhanced starting window of the current UIAbility component. The value is a string of no more than 255 bytes. Displayed in the lower part of the window. If the resource dimensions exceed the display area, the system scales it down while maintaining the aspect ratio so that the resource fits fully within the display area; otherwise, its dimensions remain unchanged. If the window height is less than 300 vp, this resource will be hidden. This field is supported since API version 19. |
  | startWindowBackgroundColor | string | Yes | Index of the background color resource file for the enhanced launch of the current UIAbility component. The value is a string of no more than 255 bytes. The background color fills the entire window and is at the lowest display layer. Transparent colors are not recommended. If this field is not configured, the enhanced starting window configuration file does not take effect, and the simple starting window configuration is used instead. This field is supported since API version 19. |
  | startWindowBackgroundImage | string | Yes | Index of the background image resource file for the enhanced launch of the current UIAbility component. The value is a string of no more than 255 bytes. The entire window serves as the container, and the fill mode is specified by the **startWindowBackgroundImageFit** field. This field is supported since API version 19. |
  | startWindowBackgroundImageFit | string | Yes | Fill mode of the background image for the enhanced launch of the current UIAbility component. The supported values are: - "Contain": Scales the image up or down while maintaining the aspect ratio so that the image fits fully within the display boundary. - "Cover": Scales the image up or down while maintaining the aspect ratio so that both sides of the image are greater than or equal to the display boundary. - "Auto": Scales the image appropriately based on its own dimensions and the component dimensions to fill the view while maintaining the aspect ratio. - "Fill": Scales the image up or down without maintaining the aspect ratio so that the image fills the display boundary. - "ScaleDown": Displays the image while maintaining the aspect ratio, scaling it down or keeping it unchanged. - "None": Displays the image at its original dimensions. If this field is not configured, the default fill mode is "Cover". This field is supported since API version 19. |
  | startWindowColorModeType | string | Yes | Dark and light mode of the starting window of the current UIAbility. It applies only for launching within the same process. The options are as follows: - **FOLLOW_SYSTEM**: The dark and light color mode of the starting window follows the system's color scheme. - **FOLLOW_APPLICATION**: The dark and light mode of the starting window follows the application's color scheme. - If this parameter is not set, the default value **FOLLOW_SYSTEM** is used. This field is supported since API version 20. |

**Figure 2** Enhanced starting window

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/vmlyX3o7RLivRs1vLO3K2g/en-us_image_0000002800109594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=E08FD265644ACF0C60FA4E9DCFC4A28D8EFBE3E4B1E34C8EF6CDACD8B2815E3F)

Example:

```
{
  "startWindowType": "REQUIRED_SHOW",
  "startWindowColorModeType": "FOLLOW_SYSTEM",
  "startWindowAppIcon": "$media:icon",
  "startWindowIllustration": "$media:illustration",
  "startWindowBrandingImage": "$media:brand",
  "startWindowBackgroundColor": "$color:start_window_background",
  "startWindowBackgroundImage": "$media:bgImage",
  "startWindowBackgroundImageFit": "Contain"
}
```
