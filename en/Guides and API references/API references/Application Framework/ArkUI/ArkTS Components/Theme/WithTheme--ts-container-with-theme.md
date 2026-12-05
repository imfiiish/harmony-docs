---
title: "WithTheme"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme
fileName: ts-container-with-theme
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Theme"
updated: "2026-12-02 11:56:14"
---
# WithTheme

The **WithTheme** component is designed to customize the theme style for a specific part of an application page. It allows for the setting of light and dark modes for child components, as well as the use of custom color schemes.

- This component is supported since API version 12. Newly added content in later versions will be marked with a superscript to indicate the version in which it was introduced.
- The APIs of this module can be used only in the stage model.
- The system components supported by WithTheme are as follows: [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge), [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper), [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu), [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker), [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker), [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker), [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox), [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup), [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio), [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress), [QRCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-qrcode), [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle), [TextClock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock), [PatternLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock), and [Divider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-divider). Since API version 26.0.0, the following components are added: [CalendarPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-calendarpicker), [UIPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-ui-picker-component), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), [Styled String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string), [Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge), [DataPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel), [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor), [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem), [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup), [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image), [ImageAnimator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imageanimator), [Counter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-counter), [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet), and [LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress).
- For usage guidelines of WithTheme, see [Setting In-App Theme Switching](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-skinning).
- Custom components decorated with the @Reusable decorator are not supported within the scope of WithTheme, and the light and dark effects may not meet expectations.

#### Child Components

This component supports only one child component.

#### APIs

WithTheme(options: WithThemeOptions)

Sets a custom theme style for specific application pages.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [WithThemeOptions](#withthemeoptions) | Yes | Color scheme for components within the scope. |

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are not supported.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### WithThemeOptions

Defines the default theme and color mode for components within the **WithTheme** scope.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| theme | [CustomTheme](#customtheme) | No | Yes | Custom color scheme for in-scope component defaults within the scope of **WithTheme**. Default value: **undefined**. The default style follows the system [default token styles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-skinning#system-default-token-color-values). |
| colorMode | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | Yes | Color mode for components in the **WithTheme** scope. Default value: **ThemeColorMode.SYSTEM** |

#### CustomTheme

type CustomTheme = import('../api/@ohos.arkui.theme').CustomTheme

Defines a custom theme.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| import('../api/@ohos.arkui.theme').[CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | Customizes the default color scheme of components within the WithTheme scope. |

#### Example

For the light and dark modes to take effect, add a **dark.json** resource file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/EfrkZReNSQe5jORy7BVsqQ/en-us_image_0000002800271468.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A5BA157D50B2EE23ED1599273904B988809B40C40DA61A83B3D3EC8EA7A6613)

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

#### Example 1: Setting the Local Color Mode

```
// Set the local color mode.
@Entry
@Component
struct Index {
  build() {
    Column() {
    // System default
      Column() {
        Text('WithTheme not used')
          .fontSize(40)
          .fontWeight(FontWeight.Bold)
      }
      .justifyContent(FlexAlign.Center)
      .width('100%')
      .height('33%')
      .backgroundColor($r('app.color.start_window_background'))
      // Set the component to the dark mode.
      WithTheme({ colorMode: ThemeColorMode.DARK }) {
        Column() {
          Text('WithTheme')
            .fontSize(40)
            .fontWeight(FontWeight.Bold)
          Text('DARK')
            .fontSize(40)
            .fontWeight(FontWeight.Bold)
        }
        .justifyContent(FlexAlign.Center)
        .width('100%')
        .height('33%')
        .backgroundColor($r('sys.color.background_primary'))
      }
      // Set the component to the light mode.
      WithTheme({ colorMode: ThemeColorMode.LIGHT }) {
        Column() {
          Text('WithTheme')
            .fontSize(40)
            .fontWeight(FontWeight.Bold)
          Text('LIGHT')
            .fontSize(40)
            .fontWeight(FontWeight.Bold)
        }
        .justifyContent(FlexAlign.Center)
        .width('100%')
        .height('33%')
        .backgroundColor($r('sys.color.background_primary'))
      }
    }
    .height('100%')
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.END, SafeAreaEdge.BOTTOM, SafeAreaEdge.START])
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/N6-mDQhkRMizAbiivSux6Q/en-us_image_0000002800111536.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAFC7994B3C7D958F9C039244285651781DCCC79C2BC96CF7C915BE45C9D6394)

#### Example 2: Customizing the Theme with WithTheme

```
// Customize the theme for components in the WithTheme scope.
import { CustomTheme, CustomColors } from '@kit.ArkUI';

class GreenColors implements CustomColors {
  fontPrimary = '#ff049404';
  fontEmphasize = '#FF00541F';
  fontOnPrimary = '#FFFFFFFF';
  compBackgroundTertiary = '#1111FF11';
  backgroundEmphasize = '#FF00541F';
  compEmphasizeSecondary = '#3322FF22';
}

class RedColors implements CustomColors {
  fontPrimary = '#fff32b3c';
  fontEmphasize = '#FFD53032';
  fontOnPrimary = '#FFFFFFFF';
  compBackgroundTertiary = '#44FF2222';
  backgroundEmphasize = '#FFD00000';
  compEmphasizeSecondary = '#33FF1111';
}

class PageCustomTheme implements CustomTheme {
  colors?: CustomColors

  constructor(colors: CustomColors) {
    this.colors = colors
  }
}

@Entry
@Component
struct IndexPage {
  static readonly themeCount = 3;
  themeNames: string[] = ['System', 'Custom (green)', 'Custom (red)'];
  themeArray: (CustomTheme | undefined)[] = [
    undefined, // System
    new PageCustomTheme(new GreenColors()),
    new PageCustomTheme(new RedColors())
  ]
  @State themeIndex: number = 0;

  build() {
    Column() {
      Column({ space: '8vp' }) {
        Text('WithTheme not used')
        // Click the button to change the theme.
        Button(`Switch Theme: ${this.themeNames[this.themeIndex]}`)
          .onClick(() => {
            this.themeIndex = (this.themeIndex + 1) % IndexPage.themeCount;
          })

        // Default button color
        Button('Button.style(NORMAL) with System Theme')
          .buttonStyle(ButtonStyleMode.NORMAL)
        Button('Button.style(EMP..ED) with System Theme')
          .buttonStyle(ButtonStyleMode.EMPHASIZED)
        Button('Button.style(TEXTUAL) with System Theme')
          .buttonStyle(ButtonStyleMode.TEXTUAL)
      }
      .margin({
        top: '50vp'
      })

      WithTheme({ theme: this.themeArray[this.themeIndex] }) {
        // WithTheme scope
        Column({ space: '8vp' }) {
          Text('WithTheme used')
          Button('Button.style(NORMAL) with Custom Theme')
            .buttonStyle(ButtonStyleMode.NORMAL)
          Button('Button.style(EMP..ED) with Custom Theme')
            .buttonStyle(ButtonStyleMode.EMPHASIZED)
          Button('Button.style(TEXTUAL) with Custom Theme')
            .buttonStyle(ButtonStyleMode.TEXTUAL)
        }
        .width('100%')
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/s0ebMVaPSzyx8KJljsaiYA/en-us_image_0000002828551425.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=B057E023903010F4CDF5ADC75A3C38E11413252D3DF86D43AB9AB6607D50DCFB)
