---
title: "Supporting Aging-Friendly Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-support-for-aging-adaptation
fileName: arkui-support-for-aging-adaptation
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Implementing Accessibility and Aging-Friendly Design"
updated: "2026-12-02 11:50:28"
---
# Supporting Aging-Friendly Design

When the system font size is enlarged, applications must ensure the overall layout remains intact without component overlapping. Applications may, based on service requirements, limit the maximum supported scale factor, adjust layouts for better compatibility with larger fonts, or employ other strategies. This document provides guidance on how applications should scale with system font size settings and defines the maximum scale factor they are required to support.

#### Application Adaptation Rules

- When the system uses a large font scale factor of 1.75× or higher, the page layout must remain intact without component overlapping or text truncation.
- Icons and images must not scale with changes in system font size.
- For non-critical text content, applications may choose not to scale with the system font size or implement a maximum font size limit.
- If scaling with the system font size causes content compression, overlapping, or truncation, implement responsive layout adjustments (for example, changing a horizontal layout to a vertical layout).
- [System components](#aging-friendly-system-component-adaptation-and-activation-methods) have been adapted for accessibility large fonts. You are advised to use system components as much as possible during development.

#### Adapting Application for Senior Accessibility (Large Fonts)

1. Enabling path
  Go to **Settings** > **Accessibility** > **Easy Mode** > **Enlarge Display** to enable large fonts.
  Scale level configuration:
  | Product Category | Font size. | Font thickness |
  | --- | --- | --- |
  | **Standard** | 1.0× | 1.0× |
  | Level 1 (+1) | 1.15× | 1.0× |
  | Level 2 (+2) | 1.3× | 1.1× |
  | Level 3 (+3) | 1.45× | 1.1× |
  | Level 4 (+4) | 1.75× | 1.25× |
  | Level 5 (+5) | 2.0× | 1.25× |
  | Level 6 (+6) | 3.2× | 1.25× |
2. Adaptation methods
  Applications do not scale with system font size by default. To enable scaling and set a maximum scale factor:
  - [app.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file) adaptation.
    Set **"configuration"** to **"$profile:configuration"** to point to the **base/profile/configuration.json** file.
    ```
    {
      "app": {
        "bundleName": "com.example.myapplication",
        "vendor": "example",
        "versionCode": 1000000,
        "versionName": "1.0.0",
        "icon": "$media:app_icon",
        "label": "$string:app_name",
        "configuration": "$profile:configuration"
      }
    }
    ```
  - Create the **profile** folder under **base** and add the **configuration.json** file within it.
    In **configuration.json**, set **"fontSizeScale"** to **"followSystem"** to enable application font scaling based on system settings. Set **"fontSizeMaxScale"** to **"1.3"** to set the maximum application font scale factor to 1.3 times.
    ```
    {
      "configuration": {
        "fontSizeScale": "followSystem",
        "fontSizeMaxScale": "1.3"
      }
    }
    ```
  - If the application needs to adapt to changes in the system font size, the maximum font size scale factor should be adjusted to 1.75 times, for some components, it can be adjusted to 2 times.
    First, set **"fontSizeMaxScale"** to **"1.75"** by following the instructions in the preceding steps.
    ```
    {
      "configuration": {
        "fontSizeScale": "followSystem",
        "fontSizeMaxScale": "1.75"
      }
    }
    ```
    Next, add the **maxFontScale** property to the **Text** component and pass **2** as the parameter. This indicates that the maximum font size scale factor for the **Text** component to follow the system font size is 2 times.
    ```
    Text('hello world!')
      .fontSize($r('sys.float.Body_M'))
      .maxFontScale(2)
      .fontColor($r('sys.color.font_secondary'))
    ```
    If the **maxFontScale** property is set for the **Text** component, the maximum scale factor set for the component is used instead of the default value.
  - If your application does not need to scale with the system font size, this property can be left unconfigured.
3. Obtain the font size and weight.
  - The config parameter of the lifecycle callbacks method [onConfigurationUpdated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-environmentcallback#onconfigurationupdated) can receive the font size ([fontSizeScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configuration#configuration)) and font thickness ([fontWeightScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configuration#configuration)).
    After a listener is registered for system environment changes, this callback will be triggered when the system configuration changes.
  - Query the system font size scale factor during application cold start.
    ```
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let fontSizeScale: number = context.config?.fontSizeScale ?? 1;
    ```

#### Aging-Friendly System Component Adaptation and Activation Methods

Aging-friendly design offers a method to enlarge selected areas or components through a long-press action with a mouse or finger. Specifically, when the system font is larger than 1×, this action on a component with aging-friendly features extracts data from the component within the selected area and presents it in a dialog box. This way, both the component and its internal data (child components) are enlarged, and the entire component is centered on the screen for better visibility.

- Aging-friendly rules
  Since components do not scale up by default when the system font scale exceeds 1x, you need to configure the [configuration tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file#configuration) to enable the component scaling feature for accessibility.
- Enabling the aging-friendly feature
  Go to **Settings** > **Accessibility**, and enable **Easy Mode**.
- Aging-friendly operations
  Long-pressing a component that supports aging-friendly capabilities triggers a dialog box. The aging-friendly operation ends when the user releases the press. When the system font size is set to be greater than 1×, the component automatically enlarges, and when the system font size returns to 1×, the component returns to its normal state.
- Aging-friendly objects
  The components that trigger the aging-friendly operation and provide the data.
- Aging-friendly dialog box targets
  The components capable of receiving and processing the aging-friendly data.
- Dialog box restrictions
  When users set the system font to more than 2×, the dialog box content, including icons and text, is magnified at a fixed 2× scale.
- Combination with other capabilities
  Aging-friendly capabilities can be integrated with other features (such as swipe and drag). When the bottom tab bar (**tabBar**) component is activated for aging-friendly features, users can swipe their fingers or use a mouse to trigger aging-friendly features for other child components within the tab bar.

| Trigger mode | Component Name |
| --- | --- |
| Long press on the system component | [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer), [tabBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#tabbar9), [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation), [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navdestination10), [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) |
| Default system font scaling | [PickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-calendarpicker-dialog), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu), [Stepper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepper), [BindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [SelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-selectionmenu), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog), [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress), [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge) |

This example uses the **SideBarContainer** component to trigger an aging-friendly dialog box through a long press of the control button. Note that the dialog box does not appear if the system font size is at the 1x setting. Instead, it appears only when the system font size is set to greater than 1x.

```
@Entry
@Component
struct SideBarContainerExample {
  @State currentFontSizeScale: number = 1
  normalIcon: Resource = $r("app.media.icon")
  selectedIcon: Resource = $r("app.media.icon")
  @State arr: number[] = [1, 2, 3]
  @State current: number = 1
  @State title: string = 'Index01';

  build() {
    SideBarContainer(SideBarContainerType.Embed) {
      Column() {
        ForEach(this.arr, (item: number) => {
          Column({ space: 5 }) {
            Image(this.current === item ? this.selectedIcon : this.normalIcon).width(64).height(64)
            Text("0" + item)
              .fontSize(25)
              .fontColor(this.current === item ? '#0A59F7' : '#999')
              .fontFamily('source-sans-pro,cursive,sans-serif')
          }
          .onClick(() => {
            this.current = item;
            this.title = "Index0" + item;
          })
        }, (item: string) => item)
      }.width('100%')
      .justifyContent(FlexAlign.SpaceEvenly)
      .backgroundColor($r('sys.color.mask_fifth'))
    }
    .controlButton({
      icons: {
        hidden: $r('sys.media.ohos_ic_public_drawer_open_filled'),
        shown: $r('sys.media.ohos_ic_public_drawer_close')
      }
    })
    .sideBarWidth(150)
    .minSideBarWidth(50)
    .maxSideBarWidth(300)
    .minContentWidth(0)
    .onChange((value: boolean) => {
      console.info('status:' + value)
    })
    .divider({ strokeWidth: '1vp', color: Color.Gray, startMargin: '4vp', endMargin: '4vp' })
  }
}
```

Switching system font sizes and long-pressing components with aging-friendly capabilities produces the following effects.

| System Font at 1× (Before Aging-Friendly Features Are Enabled) | System Font at 1.75× (After Aging-Friendly Features Are Enabled) |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/2nxueJnhRViXGSyaAsGkBw/en-us_image_0000002800109408.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=E054BD4D834A5D1F5F204007DD74F1D8BF5AE344D2977CAC1212CD823228C46B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/zOz-hwo2TOWjURnPPtrKSA/en-us_image_0000002828549305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8F87CE4A1AAB54CD92B76578D9BFF38410E08134D7E7EC917EFA5CA16282F07) |

The [TextPickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-textpicker-dialog) component triggers an aging-friendly dialog box when the system font is set to greater than 1×, which does not occur at the default 1× setting.

```
@Entry
@Component
struct TextPickerExample {
  private select: number | number[] = 0;
  private cascade: TextCascadePickerRangeContent[] = [
    {
      text: 'Liaoning Province',
      children: [{ text: 'Shenyang', children: [{ text: 'Shenhe District' }, { text: 'Heping District' }, { text: 'Hunnan District' }] },
        { text: 'Dalian', children: [{ text: 'Zhongshan District' }, { text: 'Jinzhou District' }, { text: 'Changhai County' }] }]
    },
    {
      text: 'Jilin Province',
      children: [{ text: 'Changchun', children: [{ text: 'Nanguan District' }, { text: 'Kuancheng District' }, { text: 'Chaoyang District' }] },
        { text: 'Siping', children: [{ text: 'Tiexi District' }, { text: 'Tiedong District' }, { text: 'Lishu County' }] }]
    },
    {
      text: 'Heilongjiang Province',
      children: [{ text: 'Harbin', children: [{ text: 'Daoli District' }, { text: 'Daowai District' }, { text: 'Nangang District' }] },
        { text: 'Mudanjiang', children: [{ text: `Dong'an District` }, { text: `Xi'an District` }, { text: 'Aimin District' }] }]
    }
  ]
  @State v: string = '';
  @State showTriggered: string = '';
  private triggered: string = '';
  private maxLines: number = 3;

  linesNum(max: number): void {
    let items: string[] = this.triggered.split('').filter(item => item != '');
    if (items.length > max) {
      this.showTriggered = items.slice(-this.maxLines).join('');
    } else {
      this.showTriggered = this.triggered;
    }
  }

  build() {
    Column() {
      Button("TextPickerDialog.show:" + this.v)
        .onClick(() => {
          TextPickerDialog.show({
            range: this.cascade,
            selected: this.select,
            onAccept: (value: TextPickerResult) => {
              this.select = value.index
              console.log(this.select + '')
              this.v = value.value as string
              console.info("TextPickerDialog:onAccept()" + JSON.stringify(value))
              if (this.triggered != '') {
                this.triggered += `onAccept(${JSON.stringify(value)})`;
              } else {
                this.triggered = `onAccept(${JSON.stringify(value)})`;
              }
              this.linesNum(this.maxLines);
            },
            onCancel: () => {
              console.info("TextPickerDialog:onCancel()")
              if (this.triggered != '') {
                this.triggered += `onCancel()`;
              } else {
                this.triggered = `onCancel()`;
              }
              this.linesNum(this.maxLines);
            },
            onChange: (value: TextPickerResult) => {
              console.info("TextPickerDialog:onChange()" + JSON.stringify(value))
              if (this.triggered != '') {
                this.triggered += `onChange(${JSON.stringify(value)})`;
              } else {
                this.triggered = `onChange(${JSON.stringify(value)})`;
              }
              this.linesNum(this.maxLines);
            },
          })
        })
        .margin({ top: 60 })
    }
  }
}
```

| System Font at 1× (Before Aging-Friendly Features Are Enabled) | System Font at 1.75× (After Aging-Friendly Features Are Enabled) |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/amkrs1JTSVCxDNRc0utUpQ/en-us_image_0000002828669231.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A09D9B6BFA04D571CB2CB5EC36C6124E67CFCA3752C43D0BA56C64DB1D2B6F9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/EKC8YP33Rb2v5e6vBum-kA/en-us_image_0000002800269348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=987D54356329A5E4322D3BD1DB69BE00D068E42EF81E5096D6486E8B86DBFF8B) |
