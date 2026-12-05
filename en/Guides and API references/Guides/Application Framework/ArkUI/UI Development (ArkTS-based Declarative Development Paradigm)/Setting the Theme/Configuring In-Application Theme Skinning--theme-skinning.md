---
title: "Configuring In-Application Theme Skinning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-skinning
fileName: theme-skinning
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Setting the Theme"
updated: "2026-12-02 11:50:31"
---
# Configuring In-Application Theme Skinning

#### Overview

For applications developed with ArkTS, you can switch themes within the application, such as toggling between dark and light modes or changing the skin. Note that this feature is limited to in-application use and does not apply at the UIAbility or window level. It is not available for the C API and Node-API.

#### Customizing Theme Colors

To implement theme switching for your application, you must define custom theme colors. Use [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) to specify the colors you wish to modify. Its properties are optional. Only values that need to be changed from system defaults should be specified. Unmodified values inherit from the system's default settings. For details, see [System Default Token Color Values](#system-default-token-color-values). The following is an example of how to define custom theme colors:

```
import { CustomColors, CustomTheme } from '@kit.ArkUI';

export class AppColors implements CustomColors {
  // Customize the theme color.
  public brand: ResourceColor = '#FF75D9';
  // Use $r to set different colors for the level-1 warning color in dark and light modes.
  public warning: ResourceColor = $r('sys.color.ohos_id_color_warning');
}

export class AppTheme implements CustomTheme {
  public colors: AppColors = new AppColors();
}

export let gAppTheme: CustomTheme = new AppTheme();
```

#### Setting Custom Theme Colors for Application Components

- When setting custom theme colors at the page entry point, ensure that [ThemeControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme) is executed before the page is built.
  Use the [onWillApplyTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12) callback to allow custom components to access the currently active **Theme** object.
  ```
  // Index.ets
  import { Theme, ThemeControl } from '@kit.ArkUI';
  import { gAppTheme } from './AppTheme';
  
  // Execute ThemeControl before the page is built.
  ThemeControl.setDefaultTheme(gAppTheme);
  
  @Entry
  @Component
  struct DisplayPage {
    @State menuItemColor: ResourceColor = $r('sys.color.background_primary');
  
    onWillApplyTheme(theme: Theme) {
      this.menuItemColor = theme.colors.backgroundPrimary;
    }
  
    build() {
      Column() {
        List({ space: 10 }) {
          ListItem() {
            Column({ space: '5vp' }) {
              Text('Color mode')
                .margin({ top: '5vp', left: '14fp' })
                .width('100%')
              Row() {
                Column() {
                  Text('Light')
                    .fontSize('16fp')
                    .textAlign(TextAlign.Start)
                    .alignSelf(ItemAlign.Center)
                  Radio({ group: 'light or dark', value: 'light' })
                    .checked(true)
                }
                .width('50%')
  
                Column() {
                  Text('Dark')
                    .fontSize('16fp')
                    .textAlign(TextAlign.Start)
                    .alignSelf(ItemAlign.Center)
                  Radio({ group: 'light or dark', value: 'dark' })
                }
                .width('50%')
              }
            }
            .width('100%')
            .height('90vp')
            .borderRadius('10vp')
            .backgroundColor(this.menuItemColor)
          }
  
          ListItem() {
            Column() {
              Text('Brightness')
                .width('100%')
                .margin({ top: '5vp', left: '14fp' })
              Slider({ value: 40, max: 100 })
            }
            .width('100%')
            .height('70vp')
            .borderRadius('10vp')
            .backgroundColor(this.menuItemColor)
          }
  
          ListItem() {
            Column() {
              Row() {
                Column({ space: '5vp' }) {
                  Text('Touch sensitivity')
                    .fontSize('16fp')
                    .textAlign(TextAlign.Start)
                    .width('100%')
                  Text('Increase the touch sensitivity of your screen' +
                    ' for use with screen protectors')
                    .fontSize('12fp')
                    .fontColor(Color.Blue)
                    .textAlign(TextAlign.Start)
                    .width('100%')
                }
                .alignSelf(ItemAlign.Center)
                .margin({ left: '14fp' })
                .width('75%')
  
                Toggle({ type: ToggleType.Switch, isOn: true })
                  .margin({ right: '14fp' })
                  .alignSelf(ItemAlign.Center)
              }
              .width('100%')
              .height('80vp')
            }
            .width('100%')
            .borderRadius('10vp')
            .backgroundColor(this.menuItemColor)
          }
          ListItem() {
            Column() {
              Text('Warning')
                .width('100%')
                .margin({ top: '5vp', left: '14fp' })
              Button('Text')
                .type(ButtonType.Capsule)
                .role(ButtonRole.ERROR)
                .width('40%')
            }
            .width('100%')
            .height('70vp')
            .borderRadius('10vp')
            .backgroundColor(this.menuItemColor)
          }
        }
      }
      .padding('10vp')
      .backgroundColor('#dcdcdc')
      .width('100%')
      .height('100%')
    }
  }
  ```
- When setting custom theme colors in UIAbility, call [ThemeControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme) within the completion callback of windowStage.[loadContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9) in the **onWindowStageCreate()** API.
  ```
  // EntryAbility.ets
  import {AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { window, CustomColors, ThemeControl } from '@kit.ArkUI';
  
  class AppColors implements CustomColors {
    fontPrimary = 0xFFD53032;
    iconOnPrimary = 0xFFD53032;
    iconFourth = 0xFFD53032;
  }
  
  const abilityThemeColors = new AppColors();
  
  export default class EntryAbility extends UIAbility {
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
    }
  
    onDestroy() {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDestroy');
    }
  
    onWindowStageCreate(windowStage: window.WindowStage) {
      // Main window is created, set main page for this ability
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  
      windowStage.loadContent('pages/Index', (err, data) => {
        if (err.code) {
          hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
          return;
        }
        hilog.info(0x0000, 'testTag', 'Succeeded in loading the content. Data: %{public}s', JSON.stringify(data) ?? '');
        // Call setDefaultTheme in the onWindowStageCreate() method.
        ThemeControl.setDefaultTheme({ colors: abilityThemeColors });
        hilog.info(0x0000, 'testTag', '%{public}s', 'ThemeControl.setDefaultTheme done');
      });
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/RbDlE1rgQ22w7bRPUHh38w/en-us_image_0000002828669233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=15360B8E51B647A3227370FB36C20842E78A0D3C90541DCC9CF3FA49C5F634F6)
  - When the parameter passed to **setDefaultTheme** is **undefined**, the previously applied custom theme is cleared. The color values corresponding to the theme tokens will then revert to the system defaults defined in [System Default Token Color Values](#system-default-token-color-values).
  - **setDefaultTheme** must be called after ArkUI initialization completes, specifically within the **windowStage.loadContent** completion callback.

#### Setting a Custom Theme Style for Specific Application Pages

You can use [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) to apply the color scheme of a custom theme to the default styles of internal components. Within the scope of **WithTheme**, the color scheme of components will be adjusted according to the theme's color scheme.

When using [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) in the custom node [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode), to ensure correct display, you must manually pass system environment change events to trigger a full update of the node. For details, see [updateConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#updateconfiguration12) for BuilderNode system environment change updates.

As demonstrated in the example, **WithTheme({ theme: this.customTheme })** applies the custom theme styling to all components within its scope. Theme styles can be dynamically updated by modifying **this.customTheme**. The [onWillApplyTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12) callback enables a custom component to obtain the currently active **Theme** object.

```
import { CustomColors, CustomTheme, Theme } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
// Replace $r('app.color.xxx') with the actual resource file.
class AppColors implements CustomColors {
  public fontPrimary: ResourceColor = $r('app.color.brand_purple');
  public backgroundEmphasize: ResourceColor = $r('app.color.brand_purple');
}

class AppColorsSec implements CustomColors {
  public fontPrimary: ResourceColor = $r('app.color.brand');
  public backgroundEmphasize: ResourceColor = $r('app.color.brand');
}

class AppTheme implements CustomTheme {
  public colors: AppColors = new AppColors();
}

class AppThemeSec implements CustomTheme {
  public colors: AppColors = new AppColorsSec();
}

@Entry
@Component
struct DisplayPage1 {
  @State customTheme: CustomTheme = new AppTheme();
  // Replace $r('app.string.SetCustomThemeStyle') with the actual resource file. In this example, the value of the resource file is "Set a custom theme style for a local page in the Settings application".
  @State message: ResourceStr = $r('app.string.SetCustomThemeStyle');
  count = 0;

  build() {
    WithTheme({ theme: this.customTheme }) {
      Row(){
        Column() {
          Text('WithTheme')
            .fontSize(30)
            .margin({bottom: 10})
          Text(this.message)
            .margin({bottom: 10})
          Button('change theme').onClick(() => {
            this.count++;
            if (this.count > 1) {
              this.count = 0;
            }
            switch (this.count) {
              case 0:
                this.customTheme = new AppTheme();
                break;
              case 1:
                this.customTheme = new AppThemeSec();
                break;
              default:
                break;
            }
          })
        }
        .width('100%')
      }
      .height('100%')
      .width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/JdiqrNiRSrq26O71ZF9Uhw/en-us_image_0000002800269350.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=018804EDBC8A641D622AC8948733F5CCEE788398B220739899CAD8FA732F917C)

#### Setting the Color Mode for Application Pages

Using [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme), you can set three color modes: following the system mode, light mode, and dark mode.

Within the scope of **WithTheme**, component styles adapt to the specified color mode by accessing the corresponding system and application resource values. This means that the color schemes of components are adjusted according to the chosen color mode.

In the example below, components within the scope are set to dark mode using **WithTheme({ colorMode: ThemeColorMode.DARK })**.

For the light and dark modes to take effect, add a **dark.json** resource file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/5cp1bLU0S2yXpNQQZ3kqHg/en-us_image_0000002800109412.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E0A3309BD2ECECBDE8DD6FE9ED89AC11A6067B3F03D8F794083159394635ACB)

Example of the **dark.json** file content:

```
  {
    "color": [
      {
        "name": "start_window_background",
        "value": "#000000"
      }
    ]
  }
```

```
import { ThemeControl } from '@kit.ArkUI';

ThemeControl.setDefaultTheme(undefined);

@Entry
@Component
struct DisplayPage3 {
  @State message: string = 'Hello World';
  @State colorMode: ThemeColorMode = ThemeColorMode.DARK;

  build() {
    WithTheme({ colorMode: this.colorMode }) {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          Button('Switch ColorMode').onClick(() => {
            if (this.colorMode === ThemeColorMode.LIGHT) {
              this.colorMode = ThemeColorMode.DARK;
            } else if (this.colorMode === ThemeColorMode.DARK) {
              this.colorMode = ThemeColorMode.LIGHT;
            }
          })
        }
        .width('100%')
      }
      .backgroundColor($r('sys.color.background_primary'))
      .height('100%')
      // Extend the safe area to achieve an immersive light/dark mode change effect.
      .expandSafeArea(
        [SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.END, SafeAreaEdge.BOTTOM, SafeAreaEdge.START])
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/o1PMUnoXR5WK48TbDRHrrg/en-us_image_0000002828549309.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=221A2B854B4052AAB34CEC657B355D3F1F6CE666997489D5BF5B414A65D3C4F5)

#### System Default Token Color Values

| Token | Scenario category | Light | Description | Dark | Description |
| --- | --- | --- | --- | --- | --- |
| theme.colors.brand | Brand color | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/Y_Lwfec1Qgy4j97xSakTlg/en-us_image_0000002828669235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=252401DDA1B6AD577D9C8A133FE9D4ED395A2F94383832BA44BF2D39FC469AD0) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/6LiX9qA_QaKtDqX1LatihQ/en-us_image_0000002800269352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CFEC0B16C79FD6C83D09BFC273E9B3F37236A92F4F34BA9F9E18ADA29BB46DC) |
| theme.colors.warning | Level-1 warning color | #ffe84026 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/0GcDFYOjRTKDjWpHBpc7zg/en-us_image_0000002800109414.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=B975F1D6097A0B3C9987CD897EE544F777CD8DD565EF39C43EF68E48C552384F) | #ffd94838 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/S3PWvW4uR4KD2eOiazMO7g/en-us_image_0000002828549311.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2192BD393D1EA6805162FEC14AD7A919C4E34B011C6E67A8E43BB67437738548) |
| theme.colors.alert | Level-2 warning color | #ffed6f21 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/Oo6KDTV7Rvm4-ApQPmGFoQ/en-us_image_0000002828669237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8D5B6DE5958AD34D44674068EC3A004AB00FDE4FBC5BB22BF41ED946F6D1556) | #ffdb6b42 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/oP2TJD8eQserTrTToBBJVA/en-us_image_0000002800269354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=817ABFA653CDF127CD784A2DFCB0A314F35A6837E026B71B3DBF7341A9040967) |
| theme.colors.confirm | Confirmation color | #ff64bb5c | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/R31Se8ihSHqpge__Pewqag/en-us_image_0000002800109418.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E3FB746C863F23F185C544DCDF6C68E3F5CF492DDB96CE539D75B371D6BF6B2) | #ff5be854 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/7DkeyhviTnyu7YY3xI6VMA/en-us_image_0000002828549313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D47F8EE0C052727B55455FAA216BCD3125E862A6B3922765EA7506F361E1411) |
| theme.colors.fontPrimary | Level-1 text | #e5000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/5mKP0S9YS76DIq2hDfOnvQ/en-us_image_0000002828669239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEC425A731F6F99260D6F2A91452C8757CB3CE35DDE03EC4FE6728BE0EB23F44) | #e5ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/iYI2ep1OT2qLOhSF19WDzg/en-us_image_0000002800269356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=465FA5B505C5BC642A8D68FED1A19C650983A051955E687C0FDD59ADE382C075) |
| theme.colors.fontSecondary | Level-2 text | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/eSBIayQVRVqWXMwkL2OtuQ/en-us_image_0000002800109420.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB7DD7274D69C9FED3120E9F4F28342299CDBCEACB16CE238E6813AFEC377765) | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/RSX6oLDASI-KbmizeGmvCQ/en-us_image_0000002828549315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D72456A077210B2108D0B04958A9EB2E329C34402B0D666EBD71F3B89DCA9A1) |
| theme.colors.fontTertiary | Level-3 text | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/nYfkHA34T_2lblx3LG6eqQ/en-us_image_0000002828669241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=51CF60098CFE6A7F41270DAED8097093F228727C22BF74C9465EED8409FD9742) | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/APQ3mToSRkmpQ8HO_im55g/en-us_image_0000002800269358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=25DAF1EAD19E8822F89EAFF8D1C29F14E3FD814EC08A6AF412E1572538BCA2D3) |
| theme.colors.fontFourth | Level-4 text | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/euNjHHPQTG2zBfTKSVOqgA/en-us_image_0000002800109422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=26FB1BDB24AB44876697CB806AC863C70CCCEDF70EDA147BD8DF10793BE54308) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/33DPsRxES12Dp-z_8pygWw/en-us_image_0000002828549317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E9FA9150D41C315E1796577DFB2110DE8C8DE67A7A4BDE2F904BDF267F92178) |
| theme.colors.fontEmphasize | Highlight text | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/7MEdolN0TlGqsFB7ONWfDw/en-us_image_0000002828669235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB30CF06897BC891F4A5486F40A47172F6105D140DE73F4C705AB3B53D6E5AB2) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/1ikuczM8RMy1Tx0Na2D5lA/en-us_image_0000002800269352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C284E1856C45C81C698AB31EE27F44B8A5DEFF9526B28C5A8E1B33D055C0D82) |
| theme.colors.fontOnPrimary | Level-1 text inversion | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/GCcE-qT6SEKJN5VXbvYYFw/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EC76BF76E69DF6FA32279DD08DF084697FDEFB68B6023637DE55CE6E334E192) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/7uh7n7qPQAmA0r4ik43mAQ/en-us_image_0000002800269360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3EDE68F7FE801F6932ED867AD7365C094CFC38FFCD289B7961232036783B54D) |
| theme.colors.fontOnSecondary | Level-2 text inversion | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/lnhrGq7WT06hoyY5ZmwWPA/en-us_image_0000002828549315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=01226D188714E45FB311B55DC5A96ECD7BDB5F6E16A0D3FEA5964FE87278B327) | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/sDachXkDTomVrKSCN2-i2A/en-us_image_0000002800109420.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=058FE45CA391122C6A5F20A98BA808A1750E84B33C328F289EA26788CA7B14C6) |
| theme.colors.fontOnTertiary | Level-3 text inversion | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/ZK3qORKJQKmIsg3kuDsxWg/en-us_image_0000002800269358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=32647EADFC5454420381AEEDB6FF58BEE523437B8386F1D28762F95893D2D50E) | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/sqEb2It4Qa-L64iKFtF1KQ/en-us_image_0000002828669241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD79193F9D100B3EAEB28A87E3B3816DF617E212D0E63C7BC2A7FFA93DCBE233) |
| theme.colors.fontOnFourth | Level-4 text inversion | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/5Va3wrIDT0a-uWobGMCESw/en-us_image_0000002828549317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D323CEEF27E46348929D79586269D5E5BBB5C1C9EE48C69324EF8C2102379D7) | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/tiXSlrv8SGyMb9u7OxRRIQ/en-us_image_0000002800109422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=D68477405C6855FD69F78ED406FCDB0A74F9182939EC16C644A3BC36E0BCA50F) |
| theme.colors.iconPrimary | Level-1 icon | #e5000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/T0Ph9yn0T22yUgvBiWuRRg/en-us_image_0000002828669239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=457CBE8DAF51A804994DA216AFFFD7A8D935C1D94FAC3259FF9B509BC8BB8C11) | #e5ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/cq85o1lxRYuRXV_R5SH7sA/en-us_image_0000002800269356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADA84679D63DE4F88155FAF3AEF6DE95835D4A697D567F11E5518CA21EC6AA55) |
| theme.colors.iconSecondary | Level-2 icon | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/yZM7VnSbTFmv1hthyQY8yQ/en-us_image_0000002800109420.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=470874BE29F91121EF3ADE84BCBB6CFC343B155F297EDD0A0A89DA6F61182BE2) | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Vcjyodl7Tzm75Oy-lV_-jQ/en-us_image_0000002828549315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=562FD79F0DC40B1CA9316ABD9A59700D3358BFC5FFE25A285503EAEA93881420) |
| theme.colors.iconTertiary | Level-3 icon | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/HofDB1LLRmGkZMbgq6o7bQ/en-us_image_0000002828669241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3462DF6359B75000850EDE21FE59011DE0A69019E75EE186D7565CEE2FBA5FB) | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/A5IGiAkNQnmbAhSeAd0S1A/en-us_image_0000002800269358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA410C285C04674723B06AD5A5C3179C3522C270580A3B728928C2589F873641) |
| theme.colors.iconFourth | Level-4 icon | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/D52sw37jRW2vgSVOJIIiqw/en-us_image_0000002800109422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=318C5D7EDC76A016409F43CC936DA34F94D5994CBA125A53E8AC0FBC9CCD9442) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/2INCwJtYQAKc4j4s8gPPsg/en-us_image_0000002828549317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C4416D3BF407C837F185E1B04A455B67045027EBFA9EC7C6FE0FE5B96E265EF) |
| theme.colors.iconEmphasize | Highlight icon | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/DjvvKF4yQhehJ96tV0PDIQ/en-us_image_0000002828669235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A13E7AEE5D9CD8A682F08DC279A985C6BBFCB680899111CC01AAC8667961D96) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/zKQCIas7TuOHOfN4M3I1ng/en-us_image_0000002800269352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAA79D1A0031FDDCD28D51B7ACCDF9B3F5CCD4307E435B818ED5F9250BA319B6) |
| theme.colors.iconSubEmphasize | Highlight auxiliary icon | #660a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/9TU_VkigSsmaBHOeb10pOw/en-us_image_0000002800109424.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=C46A2D77B34E60ED60C633595E0C45C14F9148E0C56025DAC41599882B5FFE18) | #66317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/Y6jt5swcS6Cmz3EgqA5DjA/en-us_image_0000002828549319.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=79DDACE055E5E2B32DC71FEEC54FED42D9B07055DB2707D243A7EA45399237AD) |
| theme.colors.iconOnPrimary | Level-1 icon inversion | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/ENTRS_RqRneijRvutmSXgw/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A8D535A16F8BDFF78B34B21BD229BACF770954BF489C1E9C6711E46444277B3) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/ICu4sUe9Rhm_wIsxkFXD-A/en-us_image_0000002800269360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1E6AAEF172972C96F6926A7D93A98B5B69AA8279AF17CF039D6508725F1350B) |
| theme.colors.iconOnSecondary | Level-2 icon inversion | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/_EahGN2cRwKfEaZ9YatW_A/en-us_image_0000002828549315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=15519F770F9417A76031DFC6E10CC601A92D839725D40C85FE8607840EA313A1) | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/Nx6yt1fKS1ez1Utvzl3BpA/en-us_image_0000002800109420.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=985722EFC051EC128A629118C9573C40121F4A3B86B8F155A185165ADB2C6E5F) |
| theme.colors.iconOnTertiary | Level-3 icon inversion | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/19JytixmRLu4BNuTsat6Ig/en-us_image_0000002800269358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF1B3F790C899E8CD80136755D59CC97D223AF2D3843489E0ED3F1A82B373FC8) | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/VFr0Al9sQd6jH0UTGLfrHg/en-us_image_0000002828669241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=8034B1BF4F244D019C6FDE07345DA0B62FE20C0D608EA174395A2708B812E137) |
| theme.colors.iconOnFourth | Level-4 icon inversion | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/Iepvv3EhROqQkGPBO9qlPg/en-us_image_0000002828549317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7408E3E6C4C6FF5E455530345A6498AFF67DAA9F78B6AEA4C76195FD7A82E446) | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/SVMDP_VcS-GZfsYYPclyZQ/en-us_image_0000002800109422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=481C62F62D4AD01317A36E34A4F79F951BA957642DC58871820CE734AD4017D1) |
| theme.colors.backgroundPrimary | Level-1 background (solid color/opaque color) | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/R8M0l8wSRnKobeLpgGpvnQ/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C0AB28447347689B788FBAB49F1909053B7CF7FAEABF3052AA50AF81F68BA25) | #ffe5e5e5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/jp9F0GyeQgq3FrVCkOoNXA/en-us_image_0000002828669245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A336CA528D6416DD1BF3CC88295DA0395A04B179E26B643E2151A953CB20EA9) |
| theme.colors.backgroundSecondary | Level-2 background (solid color/opaque color) | #fff1f3f5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/jy9jZvC_RaCGKLeLSjQBvw/en-us_image_0000002800269362.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=B60CE7727FFAF3DCFD7E4A7F11945533D42B9C665C10AA2B7E6D2292515C7D3C) | #ff191a1c | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/BwtbMgKMTM2A55tB53uitg/en-us_image_0000002800109426.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7A67C567D030DB9A5743C9AE060702A660EC6EFA9C5AA877B47C5409F2C9CB7) |
| theme.colors.backgroundTertiary | Level-3 background (solid color/opaque color) | #ffe5e5ea | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/y_2HE07NTBevfDitBmykUg/en-us_image_0000002828549321.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7974B58FDE95B68EFB73E633359B1AA76786905769BCB3710A8737812F3A4AC6) | #ff202224 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/cm4qm0DNS_ygdR9xYUtWBw/en-us_image_0000002828669247.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BC9CA99FF3428080CD20D2CDCDC4FBCD772ED40C60D7467174BB1487715A62B) |
| theme.colors.backgroundFourth | Level-4 background (solid color/opaque color) | #ffd1d1d6 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/e5oRPId5S3yvyhhdNRWzdQ/en-us_image_0000002800269364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=90DCD3DD89E3FAE5EB88AF2935C6A24564DFF83385A6895E3725F5A65993D954) | #ff2e3033 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/7N1rlznWQe68LrNtbBCxIg/en-us_image_0000002800109428.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BAAC6135B9099F03DBC01E44F35FDC340A64E45CDADD194DB637236D586E5E9) |
| theme.colors.backgroundEmphasize | Highlight background (solid color/opaque color) | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/wIiiCREVQVGMmAXjVvSpdg/en-us_image_0000002828669235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=58253D26DA5348DA0858ED31CD7CEB15A700B9326503CCF6B0EC906B8E1E9E82) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/54UzRwG-QJSwxAWXA1woKg/en-us_image_0000002800269352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C5F164FCF11138471AC91868CC70BB6A8FFCCD2FF14059D50BCB8B5BC81288D) |
| theme.colors.compForegroundPrimary | Foreground background | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/hRdam1iwTemv-Sl6J_QPJQ/en-us_image_0000002800269360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7933CC8F7D788F29392157FB6943998767D768F4FC32A85B1063E1BBC7844210) | #ffe5e5e5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/_M6fJk7ETCykEp8eDBfnsg/en-us_image_0000002828669245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=28604EE12B3698E99190D657BDABFC782A92DA56AC24C0D2F165DF47691ED6A2) |
| theme.colors.compBackgroundPrimary | White background | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/maerhXCFQY6UfUXd1b95jw/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=563E135C89CD8CF2E29499F6D1297B13512EAF2EAB2CFB878585412503B6E6A3) | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/jQDFcYyJT-is_CCIwSJVZA/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB937487F94770770286BA2EF879EE0BE569C189A3745F12861529AD925FA966) |
| theme.colors.compBackgroundPrimaryTran | White transparent background | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/z_HR1UFOSiCkNbrmyLE-7g/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2593D066831565663C3EB06D41EB0D081080863F20BBD4B569589FC075D6C79) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/ZS0rUO9qQgOfbCLFSN7dfQ/en-us_image_0000002828549317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEA1EA29428EA2DE9DD8A5F5BFC0808A3A87BE5963C2CED57F64896062A80551) |
| theme.colors.compBackgroundPrimaryContrary | Always-on background | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/glpHsfqAQeGyuEWvKfgEsA/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=8863E582BB1519B40918CCC6AA36D452B310B21F8E50414361CB5539B7C89D6A) | #ffe5e5e5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/Gdc32bs-SXaA_Qnvu1HnYw/en-us_image_0000002828669245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=96AE5D501E12959E2491302D5B589F18BA325839040A97893B00A18E466931B4) |
| theme.colors.compBackgroundGray | Gray background | #fff1f3f5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/lwHHkuGlRlSrwcfx_Ceqvw/en-us_image_0000002800269362.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=93AFAEEE83E7C71668E7D0F2E8E46EF2FCE8C562ABA741C1F9FC4D22C8D71138) | #ffe5e5ea | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/5JpN1LO4Tq6GRFRjI3ljRA/en-us_image_0000002828549321.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A5015FF70F9D690547FD124EFA3C2D80052D929216A00BE093137B1ACFEEFAD) |
| theme.colors.compBackgroundSecondary | Level-2 background | #19000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/QAoPC6nuQe-cN0pcTL7S3Q/en-us_image_0000002828549323.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=D68FB1066719E204A456F729B845770F043779A5BB97C570E14C72E42F2548C5) | #19ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/MWKQu0A4QWqT8dDAGj9Klg/en-us_image_0000002828669249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EE5E563995E1CC9AACB38E3B44EA4A547E88C36912CA7468A8FCB910B2F9DBF) |
| theme.colors.compBackgroundTertiary | Level-3 background | #0c000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/r5eM7l56TBqaMOjbWWMpWA/en-us_image_0000002800269366.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8D683EC4467B8974A9538BE67ADD036D1AB3E68B4583290F32B826FED4EDA66) | #0cffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/aYAtEjDXT1Oqc0cDi6XqzQ/en-us_image_0000002800109432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=8ABDC041071849666DBBBFF1B9642F563A71B336018DA6923DEAE50EA48B95C8) |
| theme.colors.compBackgroundEmphasize | Highlight background | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/Z9KogburSPW2rt1xRoePUA/en-us_image_0000002828669235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=60254957553924A7C8228D74FF30F740453205C3245DBF051999CD3D0014DB30) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/cFLTDh7kR6m-nTFBtcO7Ug/en-us_image_0000002800269352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5A35FFB1BE94DB10993A8D9E681C54F5AA03A075AD2CAE481A3DB151C702807) |
| theme.colors.compBackgroundNeutral | Black neutral highlight background | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/gB9pCzx0TWSn_-PaeeGpTQ/en-us_image_0000002800269360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=46F8870A51AFC034DEFE2FA47B6D6F45F2D2F85FAB8EFBE6DA1D3DBEAFC2191D) | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/Kk4xQKEjQoyn7ltDOtmmPQ/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5F71D84B4D041AF1E4703AE93C2D36D2927B1074F16827D5DDCF7F364B202BE) |
| theme.colors.compEmphasizeSecondary | 20% highlight background | #330a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/ucs77NGzTgChjJwpQe_6NQ/en-us_image_0000002828549325.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD5F2666B3D306B1C2C79C6A03698AFC32A0BCE8B5ADCF4ED919B6DAC7FD767B) | #33317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/Vn1J1tYdRYqym9GrzlLmPA/en-us_image_0000002828669251.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=24103ECB76396C6828C4401E3E68F3D843B95D590159BBD091AE9DCDF88F9684) |
| theme.colors.compEmphasizeTertiary | 10% highlight background | #190a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/W6mDM8Q0QE6I8WDtarZknw/en-us_image_0000002800269368.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=02A4D885D6B01DBC8CEC2CA28D5DCF6C702FCC8E17AC724C4040DFB0898FC528) | #19317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/tEwT72X1T_Sw-Vcid5-duQ/en-us_image_0000002800109434.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6D450BCA38EB232D1E40D66BE73651321155E308F5D3B8535B70FD0D552788E) |
| theme.colors.compDivider | Divider color | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/TDV9xkSCTNC5Y1ITaP5Elw/en-us_image_0000002800109422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FA886539AD29998D285247561C3D82A30BEEF8DD16B25D6E322B2CF99CD940A) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/OuCblNB7Rq2FYGecjHsxUA/en-us_image_0000002828549317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=85049A49868C72BB9FA3F93EAEFF77C4A61597EA3B7143A39582DE2A68C90E42) |
| theme.colors.compCommonContrary | Common inversion | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/oNnAXJKtQROSLhcWuT13Ew/en-us_image_0000002828669243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4A7C20D7E805B5482ECDB268F3241EB8579F8FC14D9AB0625768C0396BF9786) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/xtHPn2IITJmxsalR-HH-Rw/en-us_image_0000002800269360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=3ABED3869E2E9E36C603AF5E3C57FFD5E437D466CAB31260989190FC5C20743C) |
| theme.colors.compBackgroundFocus | Focused background color | #fff1f3f5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/VCsjHDjqS52JFTt5lqVkyQ/en-us_image_0000002800269362.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A482DE64D37711901A4B7C27427D97CC8FA6ED0D0F68AA1151AA554803BAA1D) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/MFo32MYWSYy1Xom3CWGhdw/en-us_image_0000002800269360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=B58BB74D78E0094A3F38BE541BEE6155318107DFBEBC5FEC500FBE1601E91BE3) |
| theme.colors.compFocusedPrimary | Focused level-1 inversion | #e5000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/3Pk_l-jWTASl7bEr1QlrmA/en-us_image_0000002828669239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=61FDA9C42127CB167A9A2B399F399DDDB5EBF34E81B1604076FA9378BF2CA3C1) | #e5ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/Bt3qlpPyQTWDbWowaOrNjg/en-us_image_0000002800269356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B498E8C69BBD43C93381FB4723135D2E19A5019B123918F80DA9E016CE0758E) |
| theme.colors.compFocusedSecondary | Focused level-2 inversion | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/R6jzS2CeTJeHpnwI_eKoNA/en-us_image_0000002800109420.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4B4F4AA09DE1B5727298363C697A1DBAA09CD6856D6BA5E1D573F4179D1D141) | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/lFyXwrtwR5-2uPeJ13PBYg/en-us_image_0000002828549315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=9046FA4D859026593715609471160F24B12AAFF9621B5DF2CC99DAAF9CFEB1E5) |
| theme.colors.compFocusedTertiary | Focused level-3 inversion | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/-BwUvwDAThWt3S7DJkNn-g/en-us_image_0000002828669241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=03A6CB67EFE711460894CE0C6AF0682AA72BEF89301E0312ED1E0597AB40AC56) | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/fbb7PwfJQOiRE0AACCFfTQ/en-us_image_0000002800269358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=929D4E804382C564AEE19225D1BE0D3CD685668B1EF09C8D263747E9B4A5D0C0) |
| theme.colors.interactiveHover | Common hover interactive color | #0c000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/vilgpjXcTSOiFQ8V5LQskQ/en-us_image_0000002800269366.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=42DFBA8C5E846EF69B304902A228E45C9995C5B633851430A1B74EB675ED4B42) | #0cffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/8uoliJTfTXSrlotPd2c6EQ/en-us_image_0000002800109432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=123FC3D160AE92A2948D930A65FAD6CCE7615EAC5354AB1B7142A28CF79BF9E4) |
| theme.colors.interactivePressed | Common pressed interactive color | #19000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/huVy6hSSRJyxhPmv2m7iOw/en-us_image_0000002828549323.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A4DAAB2C022BDA136A78274F8ADEBC1A3A5F58E15EC42F3F5736606FD756BE5) | #19ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/gpzC1UNhRmavkMx7Km3U8Q/en-us_image_0000002828669249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=F823679FE082ADEA9DA291F66B035D76A635C5727355C08F31A58F0B18E7560C) |
| theme.colors.interactiveFocus | Common focused interactive color | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/bTFs3PaJRbmNd4gvYCWdrg/en-us_image_0000002828669235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DE5B0ADAB61FC2E3C894BC4ECECD908690A7CF981200BED9BA8A70B20149395) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/CggRecncT1aDUzXzl-5RMw/en-us_image_0000002800269352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0E1BCB18C2D870E0725FDBB3F24A7F7B7E24DECC2B5890564FE049103A23BE6) |
| theme.colors.interactiveActive | Common active interactive color | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/a6y3VSgvQk-pEDT6Sj6N1w/en-us_image_0000002828669235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=753EA064E13A5DC2D2EB8476312D8F6025705B58CB66C3F82F0C36A2E2D08DB0) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/4H_Qoa5rSGyNKsYCB3vgfA/en-us_image_0000002800269352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=C853CEB0F2293ADBC627ED3EEABA7F628B094A5E4547290C9D11856D0061861E) |
| theme.colors.interactiveSelect | Common selected interactive color | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/_PO8eepPT8SrdLP6EnT1Fw/en-us_image_0000002800109422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F1AC8900362728AB343267A4BB9C265340A6B544BDC5A45EBAD433178472E96) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/33l2Ib2CR9i3y29dsSTJBw/en-us_image_0000002828549317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=313E603098071627C8CF884F7B808029DB36BB8A6889892AFBBAF8658ABD255A) |
| theme.colors.interactiveClick | Common clicked interactive color | #19000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/wm8bvhimQn6zN8xlr6YyMA/en-us_image_0000002828549323.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D4EC7AF17CD2CD3F6EE7E1F8BB3E1EF2A0A6A8314387B43114E1AB2E9580A15) | #19ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/Z9TxAk3hQ12f7QES2gNyPQ/en-us_image_0000002828669249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCE71F820C19A2F9C94F3E239EC7B98858710ADC75781AAB4C5F63E29333C1A5) |

For details about the components that can be affected by each token color value, see [Colors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#colors).
