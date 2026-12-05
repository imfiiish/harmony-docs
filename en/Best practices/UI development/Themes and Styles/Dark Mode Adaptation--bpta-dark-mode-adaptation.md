---
title: "Dark Mode Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-dark-mode-adaptation
fileName: bpta-dark-mode-adaptation
lang: en
section: "Best practices > UI development > Themes and Styles"
updated: "2026-11-23 13:48:43"
---
# Dark Mode Adaptation

#### Overview

The dark mode is a type of UI theme that contrasts with the light mode commonly used in everyday apps. The dark mode was first developed based on researches and practices in the human-machine interaction field. It does not simply change the page background to black and text content to white, but provides a complete set of app color themes that adapt to the dark mode. The dark mode is generally more soothing than the light mode. It reduces the brightness that can cause eye strain and fatigue for users. In addition, the dark mode reduces the power consumption of apps to some extent and improves the battery life.

Dark mode adaptation to apps must comply with the basic UX design principles to ensure the readability, comfort, and consistency of the app page content. For details, see [Design Principles](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/dark-mode-0000001823255497#section727953335811). The app adaptation process includes adaptation of color resources such as font colors and element background colors, adaptation of media resources such as images and icons, and adaptation of the system status bar. In addition, web pages loaded using the **Web** component need to be processed separately.

This section describes the dark mode adaptation process, and lists common problems and solutions.

#### How to Implement

After the system is switched to the dark mode, some content in the app may be switched to the dark theme, such as the status bar, background color of the dialog box, and system components. As a result, the display of in-app pages may be in disorder.

To cope with the preceding situation, you need to perform content adaptation in dark mode on your app. Currently, the adaptation mainly depends on the [Resource Directories](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#resource-directories). When the system setting (such as the system language and dark/light mode) changes, the app automatically loads the resource files in the corresponding resource directory.

The system reserves the **dark** directory for the dark mode. By default, the **dark** directory does not exist when the app is created. To adapt to the dark mode, you need to manually create the **dark** directory in **src/main/resources** and store the resources required by the dark mode in the directory. The resources required by the light mode can be stored in the **src/main/resources/base** directory by default.

When defining resources, you need to define resources with the same name in the **base** and **dark** directories. For example, **text_color** is set to black in the **base/element/color.json** file and to white in the **dark/element/color.json** file. When the dark and light modes are switched, elements that use **$('app.color.text_color')** as the color value in your app will automatically switch to the corresponding color, without requiring additional logical judgments for control.

Generally, switching between the dark and light modes does not change the structure of the app UI. Instead, the UI structure is the same, but different theme colors and images are used. In this way, the entire app remains aesthetically pleasing after switching to the dark mode. The following figure shows an example of UX adaptation in dark mode.

**Figure 1**UX adaptation in dark mode 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/qg62SYVpSD6f9lPP_IDENg/en-us_image_0000002795405554.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=7430F096A9C0217F6FA31A6A310B5E8CA4ADD5E2E2656E2A39D0DC19C52269FF)

As shown in Figure 1, the main adaptation items in dark mode adaptation are [color resource adaptation](#section1292642062514), [media resource adaptation](#section07671855272), and [status bar adaptation](#section1618831013284). If the app uses the **Web** component to load web pages, [web page adaptation to the dark mode](#section157048320276) is also required.

Currently, there are two methods for switching between dark and light modes in apps.

- Apps switch between dark and light modes based on the system settings.
  Use the [setColorMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextsetcolormode11) method to set [ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configurationconstant#colormode) to **COLOR_MODE_NOT_SET** (no color mode is set). Then, the app can automatically detect the system color mode switching during running. If the app completes the dark and light mode adaptation, it automatically switches to the corresponding color mode.
- Apps provide a toggle for manually switching between the dark and light modes.
  To switch to the dark mode, call the [setColorMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextsetcolormode11) method to set [ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configurationconstant#colormode) to **COLOR_MODE_DARK**. To switch to the light mode, set [ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configurationconstant#colormode) to **COLOR_MODE_LIGHT**.

The following table lists the adaptation items of the dark mode.

| Adaptation Item | Adaptation Content | Adaptation Mode |
| --- | --- | --- |
| Color resource adaptation | Component background color, font color, and so on | Use supported system resources.Use the **color.json** resource file. |
| Media resource adaptation | Images and icons used in the app | Use the [fillColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#fillcolor) attribute for SVG icons.Use the **media** resource directory. |
| Status bar adaptation | Different display effects of the status bar in dark and light mode, including the background color and font color of the time in the status bar. | [Adapt dark and light background colors to apps.](#li11588855163020)[Dynamically set the font color of the status bar based on the current dark or light mode.](#li6588125519306) |
| Web content adaptation | Web page loaded using the **Web** component in an app | For details, see [Setting Dark Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-set-dark-mode). |

#### Dark Mode Adaptation

#### Color Resource Adaptation

Color resource adaptation is to extract the colors of page elements to the

qualifiers directory

so that the app can use the color values in different qualifier directories in different dark and light color modes. In this way, the colors of page elements in dark and light color modes are different. If the app is not correctly adapted, after the app is switched to the dark mode, the element contrast of the app page is too low, making it difficult for users to identify the elements. The following is an example of incorrect color resource adaptation.

| Light Mode | Dark Mode |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/QMYW-VtwQG2egg25C7hUVg/en-us_image_0000002823965549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3374965CFB6CD8FFE5A9325D4EFA0614A3379E8F711B11BE18DFA7A35E1220A3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/hnxXbotLT1CyZcNFNiAsUA/en-us_image_0000002823965541.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B696E23F6F9227658547269E88CD3B3FE23895E035AAEB89345835D89D3E3C64) |

In the preceding table, the page effect is normal in light mode, but after the dark mode is used, the contrast between the text in the dialog box and the background color is lower than 5:1. As a result, it is difficult for users to identify the content in the dialog box. The key problem of the preceding effect is that if the background color of a custom dialog box is not manually specified, the system performs dark and light color adaptation on the background color of the dialog box by default. However, the content in the dialog box, especially the custom content, cannot be automatically adapted to the dark mode. Therefore, when the system switches to the dark mode, the background color of the dialog box automatically switches to dark, but the content in the dialog box is in the same color as in light mode. As a result, the content cannot be clearly viewed. There are two methods to solve this problem.

- Method 1: Use system resources (recommended). Using supported system resources will automatically adapt to the dark mode. You can obtain resource information such as system icons and colors from HarmonyOS Symbol and Full Table of Basic and Semantic Tokens.
- Method 2: Use a custom theme. If you need to customize different colors in dark and light modes, you need to use a custom theme. The following describes an example of the implementation procedure.
  1. In the color.json file in src/main/resources/base/element, define the color value of the page element in light mode. Here, the color of the text in the dialog box is black in light mode.
    ```
    {
      "color": [
        {
          "name": "text_color",
          "value": "#000000"
        }
      ]
    }
    ```
  2. In the color.json file in src/main/resources/dark/element, define the color value of the page element in dark mode. If a directory or file does not exist, create it. In this example, the color of the text in the dialog box is white in dark mode.
    ```
    {
      "color": [
        {
          "name": "text_color",
          "value": "#FFFFFF"
        }
      ]
    }
    ```
  3. Reference the custom color resource value in the code and use $r to load the custom color resource. The system automatically loads the resource file in the corresponding qualifiers directory when the app switches between light and dark modes. In this way, the colors of page elements are changed to complete dark and light color adaptation. The text color in the dialog box is defined as text_color.
    ```
    @Entry
    @Component
    struct Index {
      private customDialogComponentId: number = 0;
      private promptAction = this.getUIContext().getPromptAction();
    
      @Builder
      customDialogPositiveExample() {
        Column() {
          Text($r('app.string.authorization_succeeds'))
            .fontColor($r('app.color.text_color'))
            // ...
          Text($r('app.string.authorization_code'))
            .fontColor($r('app.color.text_color'))
    
          Row({ space: 8 }) {
            Button($r('app.string.copy'), { buttonStyle: ButtonStyleMode.TEXTUAL })
              .fontColor($r('app.color.text_color'))
              // ...
            Button($r('app.string.confirm'), { buttonStyle: ButtonStyleMode.TEXTUAL })
            // ...
          }
          // ...
        }
        // ...
      }
    
      build() {
        // ...
      }
    }
    ```

| Light Mode | Dark Mode |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/iTMiDP26QLixT-T9Oo30Og/en-us_image_0000002795565496.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E0F15CE3CDAEEA337941550994C7CB5E7B035DEE11F1119CEF7C2B0AB736F7F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/McsCFmJUTMaFGG0bNrfIig/en-us_image_0000002795405560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=05945576363ED77913EC823A5BDB1D37FA086C93B53A079AD1D5788AF231513A) |

#### Media Resource Adaptation

Media resource adaptation is to use media resources such as images or icons in different colors in dark and light modes to achieve better user experience. The following is an example of an effect in which an icon in an app is not adapted to the dark mode. Content that is not adapted is marked by yellow dotted boxes.

| Light Mode | Dark Mode |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/HQvSLKHCRAGj6HCWoXOnog/en-us_image_0000002823965545.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B224B7D09B2AC946C88BE667BE025DC8344C72673F741F6EE3B53EB16331702A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/r8VvPRhuT4WwdXHRbOxqRw/en-us_image_0000002823965537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=618B51A534690A227EC0E6E4398660FC2C70A7C7B3990DE320F40123E27B45E3) |

The key problem of the preceding incorrect example is that the icons in the app are not adapted to the dark mode. As a result, the icon color remains unchanged in dark and light modes. In dark mode, the contrast between the icon color and the background color is too low, making it difficult for users to see the icons in the app. There are two solutions to this type of problem.

- Method 1: To adapt to a simple icon of the SVG format, you only need to use the color resource adaptation and the fillColor attribute of the Image component (if the symbol is used, use the fontColor attribute of SymbolGlyph), and set different fill colors for different dark and light colors to complete the dark mode adaptation.
- Method 2: If an image or icon needs to be adapted but the icon is not of the SVG format, you need to use the resource directory for dark mode adaptation. The implementation procedure is as follows:
  1. Place the image resource in light color mode in the src/main/resources/base/media directory and rename the resource as required.
  2. Place the image resource in dark mode in the src/main/resources/dark/media directory (if any directory does not exist, create it) and ensure that the resource name is the same as that in the previous step.
  3. Use the Image component in the code to load the corresponding image resource. The resource name is bell.
    ```
    @Component
    struct Home {
      // ...
    
      build() {
        Scroll() {
          Column() {
            // ...
    
            Stack({ alignContent: Alignment.TopStart }) {
              Image($r('app.media.bell'))
                .width('100%')
                .borderRadius(12)
                .objectFit(ImageFit.Cover)
    
              // ...
            }
            // ...
          }
        }
        // ...
      }
    }
    ```

| Light Mode | Dark Mode |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/WAXaMsebRM2cPRChCp-wUg/en-us_image_0000002824005533.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AA43C2E902E708054E5AEA98482FC74B45C697ADA932BAF1D2118AD7F4FF4E2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/bdtMfocUQpC9kJTBVUq7GQ/en-us_image_0000002795405550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F348B43C28DB23C9ADB1BC0AED3B6054E828984D7647EDCB24B71A6568701B3) |

#### Status Bar Adaptation

Status bar adaptation means that different background colors and font colors are used for the status bar in dark and light color modes. If the [immersive layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#immersive-layout) is not enabled for the app, the status bar displays black text on a white background in light mode and white text on a black background in dark mode by default. If the immersive layout is enabled, the background color of the status bar is the same as that of the app. By default, the text on the status bar is black in light mode and white in dark mode. In this case, if a dark background is set in light mode or a light background is set in dark mode, the contrast between the background color of the status bar and the font color of the status bar will be too low, resulting in abnormal display. Figure 2 shows the incorrect effect.

**Figure 2**Incorrect effect of the status bar adaptation 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/8cD-teQVQKix2MPMozHR5Q/en-us_image_0000002823965539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=A70AAE359783ED9D5683FE852C4B0FEE47EE5141B7F0213E3E31EC72CF30B4E1)

The main problem is that the background color of the page is fixed as black. When the system is switched to the light mode, the text in the status bar is switched to black by default. In this case, the background color of the status bar is the same as the text color, and the contrast is too low. As a result, the text in the status bar is invisible. There are two methods to solve this problem.

- If the background color can be adapted to the dark and light modes, use the color resource adaptation solution to adapt the background color of your app. During adaptation, consider the default effect of the text in the status bar in dark and light modes.
  ```
  // src/main/ets/pages/Index.ets
  @Entry
  @Component
  struct Index {
    // ...
    build() {
      Navigation(this.navPathStack) {
        // ...
      }
      .backgroundColor($r('app.color.app_background_color'))
      .hideTitleBar(true)
      // ...
    }
  }
  ```
- If the background color cannot be adapted to the dark or light mode, or the contrast between the background color of the immersive layout and the default text color of the status bar is low after dark and light color adaptation, you need to obtain the current dark or light color state and dynamically set the font color of the status bar.
  1. Obtain and maintain the current dark and light color states in the EntryAbility, place the current colorMode in AppStorage during onCreate(), and dynamically update the dark and light color states in the onConfigurationUpdate() callback triggered by system environment variable changes.
    ```
    export default class EntryAbility extends UIAbility {
      onCreate(_want: Want, _launchParam: AbilityConstant.LaunchParam): void {
        AppStorage.setOrCreate<ConfigurationConstant.ColorMode>('currentColorMode', this.context.config.colorMode);
        hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
      }
    
      // ...
    
      onConfigurationUpdate(newConfig: Configuration): void {
        const currentColorMode: ConfigurationConstant.ColorMode | undefined = AppStorage.get('currentColorMode');
        if (currentColorMode !== newConfig.colorMode) {
          AppStorage.setOrCreate<ConfigurationConstant.ColorMode>('currentColorMode', newConfig.colorMode);
        }
      }
    }
    ```
  2. Listen for changes in the theme state variables on the page and dynamically set the text color of the status bar based on the changed dark or light mode.
    ```
    @Entry
    @Component
    struct Index {
      // ...
      @StorageProp('currentColorMode') @Watch('onCurrentColorModeChange') currentColorMode: ConfigurationConstant.ColorMode =
        ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET;
      private windowObj: window.Window | null = null;
    
      aboutToAppear(): void {
        window.getLastWindow(this.getUIContext().getHostContext(), (err: BusinessError, data) => {
          if (err.code) {
            hilog.error(0x0000, 'Index', `getLastWindow failed. code=${err.code}, message=${err.message}`);
            return;
          }
          this.windowObj = data;
        })
      }
    
      onCurrentColorModeChange(): void {
        if (!this.windowObj) {
          return;
        }
        try {
          if (this.currentColorMode === ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT) {
            this.windowObj?.setWindowSystemBarProperties({
              statusBarContentColor: '#000000'
            })
          } else if (this.currentColorMode === ConfigurationConstant.ColorMode.COLOR_MODE_DARK) {
            this.windowObj?.setWindowSystemBarProperties({
              statusBarContentColor: '#FFFFFF'
            })
          }
        } catch (error) {
          let err = error as BusinessError;
          hilog.error(0x0000, 'Index', `setWindowSystemBarProperties failed, error code=${err.code}, message=${err.message}`);
        }
      }
    
      // ...
    
      build() {
        // ...
      }
    }
    ```

**Figure 3**Display effect of the status bar adapted to the dark mode 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/ckv-8wK8Qs209TI63YyQ4A/en-us_image_0000002795405552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=308AE10C130C6DDABBB7DF03588A1260EF9C4D3994FB227A4DF4DCDDA513BE1E)

#### Web Page Adaptation to the Dark Mode

The content on the web page does not automatically switch with the system color mode.

If the web page needs to be adapted to dark and light color modes, you need to set the page style in dark mode through media query on the web page and use the [darkMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#darkmode9) attribute of the **Web** component to control whether to enable the dark mode on the web page.

For details about the implementation, see [Setting Dark Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-set-dark-mode).

#### FAQs

#### Custom Dialog Box Does Not Change with or Only Part of the Content Changes with the System Color

**Possible causes**

If no background color is set for the custom dialog box, the system adapts the default background color of the dialog box to the dark mode. However, the content in the dialog box, especially the custom content, cannot be automatically adapted to the dark mode. As a result, the dialog box does not change with the system color mode.

**Solution**

Adapt the dialog box content by referring to [the above adaptation process](#section1292642062514).

#### File Already Exists During Media Resource Adaptation

**Symptom**

When you adapt a media resource (such as an image or icon), a dialog box is displayed, indicating that the resource already exists in another directory.

**Solution**

Click **Continue** in the dialog box. This will not result in adaptation errors.

#### Sample Code

- Implementing the Dark Mode Function
