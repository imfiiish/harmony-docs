---
title: "设置应用内主题换肤"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/theme-skinning
fileName: theme-skinning
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 主题设置"
updated: "2026-11-30 07:10:45"
---
# 设置应用内主题换肤

#### 概述

对于采用ArkTS开发的应用，提供了应用内组件的主题换肤功能，支持局部的深浅色切换及动态换肤。目前，该功能只支持设置应用内主题换肤，暂不支持在UIAbility或窗口层面进行主题设置，同时也不支持C-API和Node-API。

#### 自定义主题色

当应用需要使用换肤功能时，应自定义主题颜色。[CustomTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#customtheme)用于自定义主题色的内容，其属性可选，仅需对需要修改的token字段赋值，其余token将继承系统默认颜色值，可参考[系统默认的token颜色值](#系统缺省token色值)。请参照以下示例自定义主题色：

```
import { CustomColors, CustomTheme } from '@kit.ArkUI';

export class AppColors implements CustomColors {
  // 自定义主题色
  public brand: ResourceColor = '#FF75D9';
  // 使用$r，让一级警示色在深色和浅色模式下，设置为不同的颜色
  public warning: ResourceColor = $r('sys.color.ohos_id_color_warning');
}

export class AppTheme implements CustomTheme {
  public colors: AppColors = new AppColors();
}

export let gAppTheme: CustomTheme = new AppTheme();
```

#### 设置应用内组件自定义主题色

- 若在页面入口处设置应用内组件自定义主题色，需确保在页面build前执行[ThemeControl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme)。
  示例代码中，[onWillApplyTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12)回调函数用于使自定义组件获取当前生效的Theme对象。
  ```
  // Index.ets
  import { Theme, ThemeControl } from '@kit.ArkUI';
  import { gAppTheme } from './AppTheme';
  
  // 在页面build前执行ThemeControl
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
- 若在UIAbility中设置应用内组件自定义主题色，需在onWindowStageCreate()方法的windowStage.[loadContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9)的完成时回调中调用[ThemeControl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme)，设置应用内组件的自定义主题色。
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
        // 在onWindowStageCreate()方法中setDefaultTheme
        ThemeControl.setDefaultTheme({ colors: abilityThemeColors });
        hilog.info(0x0000, 'testTag', '%{public}s', 'ThemeControl.setDefaultTheme done');
      });
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/AR3rFZY2SseGFcNnSyZ41Q/zh-cn_image_0000002797991644.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D0C95AFEBD2A092FD35319928712E6C3F650BE6FDD89E6122FFCDAF0A9EEAC5)
  - 当setDefaultTheme的参数为undefined时，会清除先前设置的自定义主题，默认token值对应的色值参考[系统缺省token色值](#系统缺省token色值)。
  - setDefaultTheme需要在ArkUI初始化后即windowStage.loadContent的完成时回调中使用。

#### 设置应用局部页面自定义主题风格

通过设置[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，将自定义主题Theme的配色应用于内部组件的默认样式。在WithTheme的作用范围内，组件的配色会根据Theme的配色进行调整。

在自定义节点[BuilderNode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-buildernode)中使用[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，为了确保显示效果正确，需手动传递系统环境变化事件，触发节点的全量更新，详细请参考BuilderNode系统环境变化更新[updateConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-buildernode#updateconfiguration12)。

如示例所示，使用WithTheme({ theme: this.customTheme })可将作用域内组件的配色设置为自定义主题风格。后续可以通过更新this.customTheme来更换主题风格。[onWillApplyTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12)回调函数用于使自定义组件能够获取当前生效的Theme对象。

```
import { CustomColors, CustomTheme, Theme } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
// 请将$r('app.color.xxx')替换为实际资源文件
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
  // 请将$r('app.string.SetCustomThemeStyle')替换为实际资源文件，在本示例中该资源文件的value值为"设置应用局部页面自定义主题风格"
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/_h4Kx_wNQwekGwZBlKkNLA/zh-cn_image_0000002826631513.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=100E66184087AB8901EE1FED9DE5924181D73210E9E50ECC259FF2D6DF99B915)

#### 设置应用页面局部深浅色

通过[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)可以设置三种颜色模式，跟随系统模式，浅色模式和深色模式。

在WithTheme的作用范围内，组件的样式资源值会根据指定的模式，读取对应的深浅色模式系统和应用资源值。这意味着，在WithTheme作用范围内，组件的配色会根据所指定的深浅模式进行调整。

如下面的示例所示，通过WithTheme({ colorMode: ThemeColorMode.DARK })，可以将作用范围内的组件设置为深色模式。

设置局部深浅色时，需要添加dark.json资源文件，深浅色模式才会生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/Jt_ZEF3IR6uIPGKOrBGbDA/zh-cn_image_0000002826511573.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C22E94DAAC4E0A6D6B28F83D67EEBFB0C9F09C3C732C778BCDA1CBAA496D9E6)

dark.json数据示例：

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
      // 扩展安全区，实现沉浸式深浅色变更效果
      .expandSafeArea(
        [SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.END, SafeAreaEdge.BOTTOM, SafeAreaEdge.START])
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/xBsRiAIvTHaFp9ig9f08Ug/zh-cn_image_0000002798151574.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=556EB5921B6A4A8A4F16F942BD68993BC910144619224BB6ABB1CE165D7616DD)

#### 系统缺省token色值

| Token | 场景类别 | Light | 说明 | Dark | 说明 |
| --- | --- | --- | --- | --- | --- |
| theme.colors.brand | 品牌色 | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/iPOjBn7aSwqQ6zSqcy_M0w/zh-cn_image_0000002797991646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF300A5E418AD347D451FCC84AC94600CC29F239BB957F5A8DEFD6DBA106C2B5) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/KPYeH1roQHCvr5FsDncSsA/zh-cn_image_0000002826631515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1E57C6B9285ECB4F868F3867461F3F53EDEAF6C5A80776BCBD5449A470F0850) |
| theme.colors.warning | 一级警示色 | #ffe84026 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/-pik-1eETyehRxz_UanlfA/zh-cn_image_0000002826511575.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0ECF5DE30E2BC7025BB550275A86E8ED32D5BFC203D479FA21CB7198413F8A9) | #ffd94838 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/hSP-iSSJQPKX50JExhlKwA/zh-cn_image_0000002798151576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EB98E4F1C73C778EC61FD09F0E987283BBB6B819C32962564A43FFB830BA384) |
| theme.colors.alert | 二级警示色 | #ffed6f21 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/5EOc23m1SxC2NgfhCrTxjg/zh-cn_image_0000002797991648.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=787D8D5375AFD05FCE0999CD59821F8E181B11DE12D9F27C282AA3255E1DF849) | #ffdb6b42 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/hQxZ5YGzRMmEdg9UNRxUuA/zh-cn_image_0000002826631517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A80C7E3895B39CB435C4DF53B9F05891614D8829AC563373B814D33FB0038F66) |
| theme.colors.confirm | 确认色 | #ff64bb5c | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/rcBznbD2QjizlGCDlBTQHw/zh-cn_image_0000002826511577.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=718DEE236A8B04838AC339280C532F45D37A93BAE04D422D4181321CF38727E9) | #ff5be854 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/L_s3fXJXRcOZmeKvA8wa_g/zh-cn_image_0000002798151578.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=47B118AEB8936A9FC1307AE00D28BE8C5BBCA0F2F48939F816AFBBE8D7D9C07A) |
| theme.colors.fontPrimary | 一级文本 | #e5000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/WzSuWpvhQCWTXdDBPDzCLQ/zh-cn_image_0000002797991650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=090A2F7AD3EB2E37A4E0507ED6EAB7659145E37EB615D73C64F31C965C3C81E8) | #e5ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/v317zG0iTcWMw8Yvv58yaw/zh-cn_image_0000002826631519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=D98C34ABEFF550FE677726B3159E15E8982047AF55D538159152D398E3A131BB) |
| theme.colors.fontSecondary | 二级文本 | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/erTqEWPXTXKLVII46VxoaQ/zh-cn_image_0000002826511579.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C520ECF73B9636244F0AC69114E9552CE276C8AD317E919870705F96A58C1F6) | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/Evsmn1fmT7-OG0A_RAj7JQ/zh-cn_image_0000002798151580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C76B48BC838E6ED600AF664782FCCC69C55040830DCDC4BBDC1E5096ED08159) |
| theme.colors.fontTertiary | 三级文本 | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/yHhCMFjyTYay8pI2p-ZxHg/zh-cn_image_0000002797991652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=118B58455EE553FDE3D2F04D9D0D84BE18A9D253B79623781B68A21875904725) | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/zPS_XY8MQoag7ejdBwK3-g/zh-cn_image_0000002826631521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=463281ACFA40D452EE1620AB6DDC7A69BA2206565A6F83D594CAA4AA1351ADD6) |
| theme.colors.fontFourth | 四级文本 | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/q3J6I3HoQ-Kt4lLMryI33g/zh-cn_image_0000002826511583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5F8431C941F256F9AD141FE220ADBA4E09004A8E39CEFE561C49C07760A0396) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/sB8K4IGJS7KBkCv3tWHqUw/zh-cn_image_0000002798151582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=7ADBF6E441CDAADA2827B7B013A815BFB1F22267DCD74A76C4F704673D2BB8C1) |
| theme.colors.fontEmphasize | 高亮文本 | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/qmE-bJXoQkefpGuHwwMdjg/zh-cn_image_0000002797991646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C2D9AE2854E4BA8BB4471B5C9220588BEC38775BAED4F408DCD9A067F230102) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/aLDnEbWgToihQZeI1EbF6Q/zh-cn_image_0000002826631515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=C341C09FAE6696D09A61E2086FBD5A71A4D78BC8E4CB76089A18F61E270597E6) |
| theme.colors.fontOnPrimary | 一级文本反色 | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/1ZQI_meCRMWr2Fu9N9UWWw/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=99A8F175F943ABDEAB3E8ECE0C3775375243EA57B08633E26EF2B29D5F2A3335) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/oypVEmM9RB6_0e3MlifvKA/zh-cn_image_0000002826631523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD454060FDD65AD6C3E6A181088898598D76DD9E9251229860D66CB3E0033C1D) |
| theme.colors.fontOnSecondary | 二级文本反色 | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/DzOwHua1TT2QVr7IQG-zQg/zh-cn_image_0000002798151580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A62D713B872CCB9B1A40BB914E9C99E81D8DCA816F82B282AA3051C8EF55E91C) | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/tl-g75IkSGmpRcsyW7CroQ/zh-cn_image_0000002826511579.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1A088EEE633F2434707F75DFE72E068D2F271810537DE7F189A282E2162FAA4) |
| theme.colors.fontOnTertiary | 三级文本反色 | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/ZbmxNPOdT5SRZAFRbE5HOg/zh-cn_image_0000002826631521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A06CB34A92E30CE5A91A61DA69C1E5BEF3CF09D3D866FD7E1F0E5ABF2DEFA728) | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/oBMJBW0BSTOsBDecalyROw/zh-cn_image_0000002797991652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDFE438B8D9F03F1C49F3EA466FEEABBE5D5F6D6EB8A96F1E0AE055C3B057F50) |
| theme.colors.fontOnFourth | 四级文本反色 | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/7dxPbrQWRxW1X5X5x3Ex-A/zh-cn_image_0000002798151582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=35F19B76167E93202986DFAA330EBFF03FA420C42A3EE018936DA2955593C40A) | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/m-Jyj8DRRZiq6UuL5RIhoA/zh-cn_image_0000002826511583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF18BD127FBD7E961D42DAA9C29237C1A96F3BE5191B78D0CEAEFE86C95A9EB7) |
| theme.colors.iconPrimary | 一级图标 | #e5000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/MaPPiUKMSteyVehHIIM59A/zh-cn_image_0000002797991650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2C5FBE2F70E0807C07C22F585579EC7021887BFC3997EC4F30C72EADD7967A3) | #e5ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/vf35QE-QSSOADZQhSJb0cg/zh-cn_image_0000002826631519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=B602C9F1831DE2FEDCCE2D2FFF9A98EE65ED9D4E5E466069D16F48F26B86CF52) |
| theme.colors.iconSecondary | 二级图标 | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/euzL8f7PTMSDWXZbplm3PA/zh-cn_image_0000002826511579.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C26814CD2538F707D29DE494DFC9A406CEBED8D4C7C7D2857780E97B07C1A53) | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/KOU5KHLYRDS7WOhl2buQKQ/zh-cn_image_0000002798151580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD3C95BD0FD80AA7D1451B241033BFC24D44E8FA67EDD675ECF1C5AD2205896A) |
| theme.colors.iconTertiary | 三级图标 | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/dnmKcVFOSgGdN81vTXkiXA/zh-cn_image_0000002797991652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1334C8B78940917E351E66C290008187113EEF03EC1AA56E77FB88A99FE9CF8) | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/n4oqfDsyQjen0sd3TqcA0g/zh-cn_image_0000002826631521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=506333767BDC3F4F27572858697275BE640FB4C83660516E08FF57CA268DFA68) |
| theme.colors.iconFourth | 四级图标 | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/BUG7w23fS72bhRBEZaEFcw/zh-cn_image_0000002826511583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4CBC1A7D74955043E9C117A8B59EA2A7DDF630B35E5498EDA356D4EAE4FBB2B) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/Y9pNc1-7SAm1O-X4Qdzfnw/zh-cn_image_0000002798151582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=F10FB7FC951B0FFE297A62F17D16A820B785708FEA226CA70007B54122B36489) |
| theme.colors.iconEmphasize | 高亮图标 | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/dqayFjPzTmeb9DRQV9r4YA/zh-cn_image_0000002797991646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=22EBE650DDA5C4DBB5CC481140AEA37776BCD136FE8A5855EEBFE08C2544F40D) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/UiSTOVqDRE26vuYI-CZEjw/zh-cn_image_0000002826631515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A81286944D5CE86653D6AA388B377F423B0C51816FF19018C084404939475084) |
| theme.colors.iconSubEmphasize | 高亮辅助图标 | #660a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/RK6QQ5DCSUSlh1vvd9ScNQ/zh-cn_image_0000002826511585.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A046622796C062FA349A292742576D6DDBFC4B70B25DA9C56B8DDC394696B66D) | #66317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/D3IcX8dWT7Gkw4QlMVe1dQ/zh-cn_image_0000002798151584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=B20FE89807E46CB75ACFB39EC945A90F0AA5D202D62B4BB0F61C8E53373C89D2) |
| theme.colors.iconOnPrimary | 一级图标反色 | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/HtZJonSURFWfRWPsfFHIPw/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7B59751E73112CCF6742CB200ACCC56EB055AFE051BF75DEAD706246E1833EB) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/jfyLgEU7SIGMIiYVaMjt2Q/zh-cn_image_0000002826631523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=472FBA0493049D5F465C7681E3F7B05F3CD2761FB46280EF3D3B6C82B758B28D) |
| theme.colors.iconOnSecondary | 二级图标反色 | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/_tB2HOJpS76Enw8WQqkhog/zh-cn_image_0000002798151580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=352C845FF90177E125E88E29B781C4ED0CCF2FE129C0A6361059D26580D7861B) | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/i8JoW65JShqhcTxZtVhg9Q/zh-cn_image_0000002826511579.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=4907FEBF1248E84F8DCE8CD29892C6C1642652589A01A2458B5CDD10B71FEA53) |
| theme.colors.iconOnTertiary | 三级图标反色 | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/nuv_FZVoRaKSZpjq2QJO8Q/zh-cn_image_0000002826631521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7AB33ED8632B8451FC667DDE1473C8DA4DB9EFF400DACEA0C22F9C4E81C848D) | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/CsTacypbQCuPtQ-MPIPCFA/zh-cn_image_0000002797991652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EFA2EDA8E89069287DB43C4C9DDDB4AFA28682F92869D2D84D22056B3AB14E8) |
| theme.colors.iconOnFourth | 四级图标反色 | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/gwoXHjESQjCAmCfbOeO8iw/zh-cn_image_0000002798151582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FBC1CAD51E94709DD1861A25FFE79FD0B4D04AEC7DDCE84B8355C7059A30274) | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/3L-MOFKzR_2DEjFUC9PVxQ/zh-cn_image_0000002826511583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1BEA75EEF87142FA88F92DF38B01EE1F5366E93E74D4D7F3902FC0532146E9E) |
| theme.colors.backgroundPrimary | 一级背景（实色/不透明色） | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/Nn1SPdTiQ5Wc4AHQ2aeddA/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=49045714315529FDBED0323059709FD494C65690C3F097706A3E8F49A15D4B06) | #ffe5e5e5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/AWR7W20GTSSp4oDmHS8K6A/zh-cn_image_0000002797991656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECA0C4B9BE60B09AC2155E893B58C48F156B0E15BA5B2D1159F9E7CBF282CC42) |
| theme.colors.backgroundSecondary | 二级背景（实色/不透明色） | #fff1f3f5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/h3X_meZQTtWxtpZ30OKS9w/zh-cn_image_0000002826631525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=768B2484BA48A09D4A28319828DB4F140BDF5B0488A1E2CB820485D662F312E3) | #ff191a1c | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/MLrKMy1eQT-A8svnb62nXw/zh-cn_image_0000002826511587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EFD9A6D5360944D0518009724C6C6B99CBF949D9E609B3F034A93F5DAC6C5A1) |
| theme.colors.backgroundTertiary | 三级背景（实色/不透明色） | #ffe5e5ea | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/6cnsIc67S9K7anhUruuDyA/zh-cn_image_0000002798151586.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=58205A6BFABAE7525F904E2BC0132CDAD6DA89E2174E4B8C3570E45D8513187B) | #ff202224 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/ESnzqJRxS5iUS3wHJE8GlQ/zh-cn_image_0000002797991658.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=468CC790915103684E742CF8D4FC481674B3F22B11500B3AD614C0B46D6E6E87) |
| theme.colors.backgroundFourth | 四级背景（实色/不透明色） | #ffd1d1d6 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/lh7c6VSpTPm97YqNwNHDuQ/zh-cn_image_0000002826631527.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=131C2FC22A646B690E63F3525A0068941493DBAB106977B65E4120428797F175) | #ff2e3033 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/opmb4pN7RASNsxqqTogDdA/zh-cn_image_0000002826511589.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=992039D2E00316F050C115735BEBD175AF8E44572FB7D38EFAE6E9ECC65DA9B3) |
| theme.colors.backgroundEmphasize | 高亮背景（实色/不透明色） | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/sVjcbLhJQBaW2hLizvuGqA/zh-cn_image_0000002797991646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E93C4B4D2490462A4F1E0EC847A7FA6166237128B2C52A26EDD053FD0AF3415) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/x9z13LqgTZairVYNNbv8jQ/zh-cn_image_0000002826631515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACAF11BA7FDF5D5F32FBDFBB9479869131D383153F6C885ED55E4608A23CAA87) |
| theme.colors.compForegroundPrimary | 前背景 | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/I3bQ-ikFQHqYXnCOoBE_zg/zh-cn_image_0000002826631523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=00EBF103B89F9EC84CE9FDFD493AF4F0E069DA749E0F84B7111D716E5F730994) | #ffe5e5e5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Mo8d4mueQRagRVkudc9_IA/zh-cn_image_0000002797991656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=08380250A3124D48C271746792F06317C5ECE338A0EC145FD496C5D9E5050115) |
| theme.colors.compBackgroundPrimary | 白色背景 | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/o7hREmJ6TyiL7pc1iCUpSw/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0B93720F685232D84FA3E6B798373C32FC7DFD3507BA689F96EE5143A1B5B2E) | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/W8V6ST7HRQaO4UxJj5UhSQ/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=778658BC53716CA6092DF1BA9E78ADFEEB2AE846D7CC90EDA2564E2B200C58E6) |
| theme.colors.compBackgroundPrimaryTran | 白色透明背景 | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/Nk7BWiZeQYyY-ufhnnI1rw/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=27B6C4DD3DC52AA4959FF663EDF026C3766FE7AC9E248D4D112F5452BB90A7CD) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/Q6HKa8LKSgeZO5CoKjRHfQ/zh-cn_image_0000002798151582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=A70814BDF231E03DC1CAC9FD9444B8BD7576895D6171BCB52F3262C3D223CB73) |
| theme.colors.compBackgroundPrimaryContrary | 常亮背景 | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/JTB36DKlRqW0IUTcmsSytg/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BF997E1173E2B7649134810D294DE91A31B51F78E3860CF816A04E16251C9ED) | #ffe5e5e5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/gOBbrnvgQnWwsBOM1SLpyw/zh-cn_image_0000002797991656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EADAD6A8A853B106BD8FF09BE56211439206AC5040D1C6203E53043A85671FC) |
| theme.colors.compBackgroundGray | 灰色背景 | #fff1f3f5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/PfjMYrLRT6ecUGWHHXTIlA/zh-cn_image_0000002826631525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E5A674E05C10C5D4BA843951CB1E145523651190032822A54BE055746BB1FA9) | #ffe5e5ea | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/xK8DEOFNQ3ymjt-hbPK7ew/zh-cn_image_0000002798151586.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CFB2BF20ADDD7E0B4C2BAA50B0DBDE29B97E3E8721F0EA67F6FF094A0FFBFBC) |
| theme.colors.compBackgroundSecondary | 二级背景 | #19000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/9CJiIyldRpui_M3SARJaLA/zh-cn_image_0000002798151588.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=F33182B19EF30FFD21870FEBF850B2D906447A295F9DBF87DE66B0EBAA192962) | #19ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/Ut4VsrtpQhanZHcsF4pauw/zh-cn_image_0000002797991660.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B3A8B6A692D348BA56E2A6FA526C91021862ABC5C7E1E0CC832B7EA9963F78F) |
| theme.colors.compBackgroundTertiary | 三级背景 | #0c000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/ln9D7EMJThmQkfoG4yFLNg/zh-cn_image_0000002826631529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFB7351BD987FABD5B1F4D2533846F9C299B757E2FF4AB14E856975C68885454) | #0cffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/iuZctOKCS3ib1U9vUCuHEw/zh-cn_image_0000002826511591.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A133D5F8651C866B4412AFB5B56226D4C03C1B839D736CCD93F8E4F60B66E15) |
| theme.colors.compBackgroundEmphasize | 高亮背景 | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/KTTJVqrKR3yK3dOCPQRyBw/zh-cn_image_0000002797991646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F2442E655CDEAD4D425403CEC442A4FD3C60B9A61EE2583C81BAAF98FA58C33) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/HCPUO241SgGnVwjY_ABOJg/zh-cn_image_0000002826631515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF3B91ADB6B5B2F3059CDE665354782982015C6FE08EDF86B8E0F7324751210A) |
| theme.colors.compBackgroundNeutral | 黑色中性高亮背景 | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/HVcHfHz2RZiHuBbLuKFC3w/zh-cn_image_0000002826631523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=677D4F5FB3A56938852BEC1101DE7D9647DAEEA862BACEA3CA2ECE874847634A) | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/POssUcPcT1GEbljhkeg4IA/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=56E3DFDF5901551BCC3BBB41F0AE1E0BEE90E64E7346270FBCB2CBF8F879D1C7) |
| theme.colors.compEmphasizeSecondary | 20%高亮背景 | #330a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/ulGIjz7ORx2lin5ObeDVWw/zh-cn_image_0000002798151590.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8DCD1C4F4F5030F177B719FED08AF7F1C8A0FB4DAEB14B41923BE64A2C3F8D0) | #33317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/79hvVNirRCewMkKgh3_GSQ/zh-cn_image_0000002797991662.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=50335394194DA77B1546E09140447B316D0D3BFED5DAD8F15B5489CEB9E01ACD) |
| theme.colors.compEmphasizeTertiary | 10%高亮背景 | #190a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/rC0t6SBGQAW_SrleA0pJiQ/zh-cn_image_0000002826631531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D237CE38BE1A30024AED16AC4D7D2C0C482DE5B43AA78BDB9552F2837E1B32E) | #19317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/6tEKiBALQJWEMNayQO2Zig/zh-cn_image_0000002826511593.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDF0C5A5696C02A846A5DA347625F8BD70FD1E09F01B4D48F7A37449167CFAEB) |
| theme.colors.compDivider | 分割线颜色 | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/--TKqSSgRKWCyJJcNMbiiw/zh-cn_image_0000002826511583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC72C5880DD5920B8D049794E5A062454C80B222EE49D55FEAD0878A6F475441) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/dS1ijW_kRNGOsewShkJ3fQ/zh-cn_image_0000002798151582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=31E8B7E927472FEFEDD2D593E1BFCEF551DE649A520B93E2B21D20B898C91CDD) |
| theme.colors.compCommonContrary | 通用反色 | #ffffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/_GwYra6pSbuPvicVj3Pa8g/zh-cn_image_0000002797991654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAD6E8644AD4DFB8132F0C0C642969FDFA6C5B1D34B2E8732D6F0AF77AE078D5) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/X7A13rZBQm-XneAR0kxFhw/zh-cn_image_0000002826631523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6744CA03D3540E67B6FF3281C052696A4A68EB9E804DA75AD0F8CF883D9F81B) |
| theme.colors.compBackgroundFocus | 获焦态背景色 | #fff1f3f5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/muxfKmM-QgKjEjG6FSfM2Q/zh-cn_image_0000002826631525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=59C43801C1599D4CB6563827B5CF5C9661E2D58B92F9B33A52BDD1F3E9FFC8A3) | #ff000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/rSr7zgW-T3-ePBTal-u0aA/zh-cn_image_0000002826631523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=495924EE2D92671922351130B8F0F99182303A55E268C98614DACFBE1335D69F) |
| theme.colors.compFocusedPrimary | 获焦态一级反色 | #e5000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/Zt4-sNO7ToOYIhiuLkBibA/zh-cn_image_0000002797991650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB6B3A5B1F1A1245D5E1DE4C38D9E2CF0A9945C51C4DBC656CF7CF4B146C5A15) | #e5ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/hJUiNDs2TRyqmtDVu9oHBQ/zh-cn_image_0000002826631519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=83D66D9BDF996B5CA5DF920F77297006AC3A9CB880855A456F7624E3FCF42D67) |
| theme.colors.compFocusedSecondary | 获焦态二级反色 | #99000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/pUZFVtE7S-y7q8zXRybCEw/zh-cn_image_0000002826511579.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=8013F4E122D0EB5327F29323C5428FF334837B11C110BBC03A52D0DA0C5FDED1) | #99ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/2WwTq4LRRHSv9AIbkWUD5A/zh-cn_image_0000002798151580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=D829374BB1866EC8DA09802B81782FFC9EE3CE0CA8874B25210E68BF374BECE1) |
| theme.colors.compFocusedTertiary | 获焦态三级反色 | #66000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/pcCw2zySTquSYGnHSKLflQ/zh-cn_image_0000002797991652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F3D843A4AD383737258D1CD28F022E249DB2A92DC1A9DFDE1063789283A9E5C) | #66ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/9SztQ8HEQduuRg2ZBLwf8g/zh-cn_image_0000002826631521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC92698E5DC208C97F41DE5E88D01708B317AA03BEF30C6AFEA8F756F7F5C0BE) |
| theme.colors.interactiveHover | 通用悬停交互式颜色 | #0c000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/Y8XErJfRSwyNDvnRsH7yPw/zh-cn_image_0000002826631529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C9061A5F821704365A60DA9E500A4304D4DA233FB7C6138E8025C9AA5D515AA) | #0cffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/G3j3AOx_R_GHy_ITC_d8KQ/zh-cn_image_0000002826511591.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=75EABF4A454F1BB858D784D248C03D0DC9F0D17C83C87F1F9E523B1BA0845D4B) |
| theme.colors.interactivePressed | 通用按压交互式颜色 | #19000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/ctyDaAFYTEe0gnV-ILIqlw/zh-cn_image_0000002798151588.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=83BE2FBCA157B198CFBFC40138ECCE6ED4CC964F886001E193DBEE3B6D3F38B7) | #19ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/APAk09aGTsWKRdPu1x2weA/zh-cn_image_0000002797991660.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=D34CFCE51313A45D73198A59A110E45BCFBB2145C5354B7961F8FC7FEA3451F3) |
| theme.colors.interactiveFocus | 通用获焦交互式颜色 | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/7PUzPwCRSpKxu25CIaSrDw/zh-cn_image_0000002797991646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C02277CDB69B7C4C1E6791B54B89401F3CDAB84ABD2878FA952C53F15C1F172) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/mH7bhSv6Rpa0-uFcqhiOOw/zh-cn_image_0000002826631515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=7174AE9CE4066800E9BBB5F53D34720B2EFF133105D6EF1CDDAF79244E50B26F) |
| theme.colors.interactiveActive | 通用激活交互式颜色 | #ff0a59f7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/pHQOL1wyRLezmMtExd-SIQ/zh-cn_image_0000002797991646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=284520601ECFC1E2D17F1CE21D7DB852B710EE530D6EEF06D73FFBF89AC41C7E) | #ff317af7 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/turvFcl6REuOcuSDXTRwfg/zh-cn_image_0000002826631515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=73737EBAB3D5D2160FA10B7F6CDE94391967A6C017482794604C4D33B21FFE2B) |
| theme.colors.interactiveSelect | 通用选择交互式颜色 | #33000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/4YwauBP7TbGzUcXGMYFq8w/zh-cn_image_0000002826511583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=50923F5AA68AA2DBCA9EF186EF34236131C8D41F454F8AE7825D17FB2DCF9A67) | #33ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/_9CKYkIASVWjmxZxcZrDhQ/zh-cn_image_0000002798151582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C3F2F4A68922B15195E9789E792436BEEED76D66F1B969F47DEA84D7ED6E1F9) |
| theme.colors.interactiveClick | 通用点击交互式颜色 | #19000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/VLmDG_ywTJeh64AXKhKTmg/zh-cn_image_0000002798151588.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B09B68EA1B83618CC0038C090ABA16F506C6046E3F2DC71BFD045E345695B1C) | #19ffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/N2L7dwL_RQiL3_UnnNj32g/zh-cn_image_0000002797991660.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D92BE8EBD929544D08D5AE9153672EFBDF66D65E70F328FD95E772DB9ED63A7) |

各个token色值可影响的组件可参考[Colors](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#colors)接口说明。
