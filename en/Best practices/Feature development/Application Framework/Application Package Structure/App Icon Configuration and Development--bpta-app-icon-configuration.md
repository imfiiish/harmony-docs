---
title: "App Icon Configuration and Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-app-icon-configuration
fileName: bpta-app-icon-configuration
lang: en
section: "Best practices > Feature development > Application Framework > Application Package Structure"
updated: "2026-11-23 13:48:52"
---
# App Icon Configuration and Development

#### Overview

An app icon is a visual symbol composed of graphics, text, and colors. It represents app features and can be displayed on the device home screen, in the app list, in the app store, and across other interfaces to help users quickly identify, distinguish, and launch the corresponding app.

App icons can be classified into single-layer icons and layered icons.

- Single-layer icon: an image that can be decoded into a PixelMap.
- Layered icon: a JSON-format icon composed of a foreground image and a background image.
  - Foreground image: usually the main element of an app icon, such as the main graphic, logo, or text of the app. The image must be in transparent PNG format.
  - Background image: a solid-color image that is overlaid with the foreground image to form a complete app icon. The background image cannot contain transparent pixels.

This section describes how to configure app icons and provides common development scenarios.

- Generating Icons Using DevEco Studio: describes how to use DevEco Studio to convert a layered icon into a single-layer icon or convert a single-layer icon into an atomic service icon.
- Configuring Icons Across Scenarios: describes the usage scenarios and configuration methods for app icons and starting window icons.
- Developing Icons: describes the main development scenarios for app icons, including Dynamically Switching an App Icon and Displaying an App Icon.
- Icon Specifications for App Release in AppGallery Connect: describes the standards that app icons in the app package must meet upon release and the specifications for uploading app icons to AppGallery Connect. This helps you understand relevant requirements and shorten the app review and release period.

Before you start, you are advised to learn about [app icons](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/application-icon-0000001953444009) and [app development preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).

During app icon design, you are advised to prepare icon resources in the corresponding format by referring to [Application UX Standards for General Devices](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-general-0000001760708152) and [Icon Specifications for App Release in AppGallery Connect](#section1470095312575).

#### Generating Icons Using DevEco Studio

#### Single-Layer Icon

To convert a layered icon to a single-layer icon, use the Image Asset feature in DevEco Studio. For details, see [Generating a Single-Layer Icon](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-apply-generated-icon).

During app release, the **icon.png** (216 px × 216 px) image in the **phone-xxxldpi/media** directory (generated when the device type is phone) can be used as the app icon for uploading to AppGallery Connect.

#### Atomic Service Icon

When creating an atomic service project, you can use the atomic service icon generation capability. For details, see [Generating Atomic Service Icons](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation).

#### Configuring Icons Across Scenarios

#### App Icon

An app icon is typically used in the following scenarios:

- Home screen
- App list
- Notification panel

The effect is as follows.

| Home Screen | App List | Notification Panel |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/zZnd6cEHQUO0i9FtphBpuQ/en-us_image_0000002823964991.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=A632AFC780C01E4751FBA91EC588437825D4A5F1550B23D9D2CCF97E14AF8332) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/JQCD1KvGRgW4xR5MxSK7aA/en-us_image_0000002824004979.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB40937C30DF785A90265DFFB9387271DD35BD43EBF333A153D9141ABF70B473) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/wsqzpzbZQ_WbceMPvsQHRQ/en-us_image_0000002824004983.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE4CB28833829C09738A185C5AB89B1FF418283B417923CF54605B5064E1FC40) |

You can configure a single-layer icon or a layered icon for your app. For details, see [Configuring a Single-Layer Icon and Label](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/layered-image#configuring-a-single-layer-icon-and-label) and [Configuring a Layered Icon and Label](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/layered-image#configuring-a-layered-icon-and-label).

For lite wearable apps, you should configure the **icon** and **label** fields under the **abilities** tag in the **entry/src/main/config.json** file. For details, see [lite wearable app icon configuration](#li15169114820415).

#### Starting Window Icon

The starting window is displayed when the app process is not running or the app content is not completely loaded. The starting window bears the brand display feature of the app. The starting window is mainly used in the following scenarios:

- If an app is launched without background processes, the starting window is displayed first.
- If an app transitions to the background during startup, the starting window is displayed in the multitasking view.
- If an app proactively exits and no snapshot is generated, the starting window is displayed during the exit animation. To terminate all processes of an app, you can call the ApplicationContext.killAllProcesses() API.

| App Cold Start | App Transitioning to the Background | App Exit |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/I1exzpQ6QGe39d9w_x8XOQ/en-us_image_0000002795564946.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=22A6A4E9A81E128DD1F6AE2315C451317F9EAE181E0557F06230B1AA7F7AE1D6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/PCYYMTBqRP-knVrvRLbFZw/en-us_image_0000002824004985.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=573E23BA8E49D9A6698B2174EBD11E4CCE19FD9DA3FF9C3F941DEB450F8B1EDF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/OVdROz5DTRCrhp6jPNOqCw/en-us_image_0000002795564940.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF7262C3FF604D9A84D7DBA3C4DEE31B29FB1F1E0F29879CF9E584B272DF40F1) |

You can configure starting window icons in either of the following ways:

- Simple starting window
  Configure the **startWindowIcon** (starting window icon) and **startWindowBackground** (starting window background color) fields under the [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) tag in the **module.json5** file. Generating a single-layer icon (see [Single-Layer Icon](#section1982161535013) for details) produces **icon.png** and **icon_startwindow.png**, where **icon_startwindow.png** can be used to configure the **startWindowIcon** field. You are advised to configure the **startWindowBackground** field in the **color.json** file under the **resources/base/element** directory.
  ```
  "startWindowIcon": "$media:icon_startwindow",
  "startWindowBackground": "$color:start_window_background",
  ```
- Enhanced starting window
  Since API version 19, the **startWindow** field can be used to configure an enhanced starting window. The procedure is as follows:
  1. Add the following files to the resources/base/media directory:
    1. icon_startwindow.png: icon file.
    2. illustration.png: illustration file. If both the startWindowAppIcon and startWindowIllustration fields are configured, only the icon is displayed.
    3. brand.png: brand logo file.
    4. bgImage.png: background image file.
  2. Create a start_window.json file in the resources/base/profile directory.
    ```
    {
      "startWindowType": "REQUIRED_SHOW",
      "startWindowColorModeType": "FOLLOW_SYSTEM",
      "startWindowAppIcon": "$media:icon_startwindow",
      "startWindowIllustration": "$media:illustration",
      "startWindowBrandingImage": "$media:brand",
      "startWindowBackgroundColor": "$color:start_window_background",
      "startWindowBackgroundImage": "$media:bgImage",
      "startWindowBackgroundImageFit": "Contain"
    }
    ```
  3. Configure the startWindow field under the abilities tag in the module.json5 file.
    ```
    "startWindow": "$profile:start_window",
    ```
  For details about the field configuration requirements and enhanced starting window diagram, see [Configuring an Enhanced Starting Window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/launch-page-config#configuring-an-enhanced-starting-window).

#### Developing Icons

#### Dynamically Switching an App Icon

You can leverage the icon management service to dynamically switch an app icon without upgrading the app version. For example, you can add festival elements to the app icon, such as lanterns for the Lantern Festival and mooncakes for the Mid-Autumn Festival. The development process is as follows:

- Dynamically managing app icons in AppGallery Connect
  1. Send an email to the operations personnel to request the icon management service.
  2. Sign in to AppGallery Connect, click Apps and atomic services to view the list of released apps, select an app for which the icon management service has been enabled, and go to Distribution > Services > Icons.
  3. On the icon management page, you can create, edit, update, and delete icons.
- Dynamically switching app icons using AppGallery Kit
  1. Call the appInfoManager.queryDynamicIcons() API to query dynamic icon information.
  2. Call the appInfoManager.selectDynamicIcon() API to switch the dynamic icon by icon ID.
  3. Call the appInfoManager.disableDynamicIcon() API to restore the default icon.
  For details, see [Dynamically Switching App Icons](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-appinfo-use).

#### Displaying an App Icon

UI Design Kit provides app icon processing capabilities that support both a single-layer icon and a layered icon and label. You can use the [hdsDrawable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsdrawable) module to process app icons and obtain the processed icon data object. Typical use cases include:

- Displaying the app icon in an app list, such as the app list in Settings.
- Displaying the app icon on the app details page, such as the app version information page.

The following describes how to display an app icon in the app list:

- Displaying a layered icon
  1. Add the foreground image and background image (icon_foreground.png and icon__background.png) to the entry/src/main/resources/base/media directory, and configure the layered icon file (for example, drawable.json) in the directory.
    ```
    {
      "layered-image":
      {
        "background" : "$media:icon_background",
        "foreground" : "$media:icon_foreground"
      }
    }
    ```
  2. Call getDrawableDescriptor() to obtain the original layered icon information, and call hdsDrawable.getHdsLayeredIcon(), hdsDrawable.getHdsLayeredIconAsync(), or hdsDrawable.getHdsLayeredIcons() to obtain the processed PixelMap object.
  3. Use the List and Image components to display the app list with icons.
  For details about the sample code, see [(Recommended) Layered Icon Processing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-layered-process).
- Displaying a single-layer icon
  1. Configure a single-layer icon file (for example, normal_icon.png) in the entry/src/main/resources/base/media directory.
  2. Call getDrawableDescriptor() to obtain the original single-layer icon information, and call hdsDrawable.getHdsIcon(), hdsDrawable.getHdsIconAsync(), or hdsDrawable.getHdsIcons() to obtain the processed PixelMap object.
  3. Use the List and Image components to display the app list with icons.
  For details about the sample code, see [Single-Layer Icon Processing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-normal-process).

#### Icon Specifications for App Release in AppGallery Connect

When releasing an app or atomic service, you need to upload the app package and app icon. You must preset icon resources in the app package to ensure compliance with UX requirements and review criteria.

- Icon specifications in the app package
  - App icons must be in PNG format and must comply with the multi-platform icon resource specifications.
  - App icons cannot be cropped with rounded corners or added with padding.
  - App icons must display correctly without noticeable blurring, stretching, compression, or aliasing.
  - App icons configured for a lite wearable app differs from that for a wearable app. The following table lists the differences.
    | File Name | Resource Layer | Resource Shape | Resource Size | Typical Scenario |
    | --- | --- | --- | --- | --- |
    | icon.png | Single-layer | Round | 104 px × 104 px | Launcher |
    | icon_small.png | Single-layer | Round | 92 px × 92 px | Permission management |
- Icon specifications in AppGallery Connect
  - The app icon uploaded to AppGallery Connect must meet asset specifications.
  - The uploaded icon must be the same as that in the app package.
  - The icon must be relevant to the app's features and purposes, and must not contain misleading, irrelevant, or inappropriate information. For details, see App Information.

#### FAQs

#### What should I do if the icon configured in the app.json5 or module.json5 file does not take effect?

**Symptom**

1. App icons are stored in the entry/src/main/resources/base/media directory, with the foreground and background images configured. However, the icon displayed in the app does not match the one specified in the module.json5 file.
2. The app icon is configured in the app.json5 file, but the app displays the icon configured in the module.json5 file instead.

**Possible Causes**

1. The app icon configured in the app.json5 file takes effect when the UIAbility tag is not configured in the module.json5 file, or entity.system.home is not configured for entities or ohos.want.action.home is not configured for actions under the skills tag.
2. If the AppScope/resources directory and the entry/src/main/resources directory contain files with the same name, the resource files with the same name in the entry/src/main/resources directory will be overwritten by those in the AppScope/resources directory during compilation and building. In this case, the overridden app icon configured in the module.json5 file is displayed.
3. If UIAbility is correctly configured in the module.json5 file and the icon file in the module has a different name from that in AppScope, the app icon configured in the module.json5 file will be displayed according to the configuration priority and build policy.

**Solution**

1. If the app icon configured in the app.json5 file needs to be displayed and the APIs used by the module do not depend on the icon and label fields in the module.json5 file, you do not need to configure the corresponding fields in the module.json5 file, or you need to ensure the icon resources in the module are the same as those in AppScope.
2. To display the app icon configured in the module.json5 file, you can rename the icon file in AppScope. For example, rename the layered icon file to app_layered_image.json, the foreground image to app_foreground.png, and the background image to app_background.png.
  **app.json5** file
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/Y3caseGVTxKrlIGaNqAO4A/en-us_image_0000002795405006.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1CE94068717B82A0B178CBAEA9A3E39AB7F8D0C3F1AFE0C5647AF434620C090)
  **abilities** tag in the **module.json5** file
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/M1XnPPKGTBSx6EPCLhsc6A/en-us_image_0000002795564948.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=341E6CFC672D8610D0168E1EA2C67163AC850783BD374F1ADDE3E4C37CEA152C)
