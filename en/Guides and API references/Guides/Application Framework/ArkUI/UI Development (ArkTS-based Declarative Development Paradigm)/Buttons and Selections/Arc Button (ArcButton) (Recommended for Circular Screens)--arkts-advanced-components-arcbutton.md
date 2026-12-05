---
title: "Arc Button (ArcButton) (Recommended for Circular Screens)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-advanced-components-arcbutton
fileName: arkts-advanced-components-arcbutton
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Buttons and Selections"
updated: "2026-12-02 11:50:45"
---
# Arc Button (ArcButton) (Recommended for Circular Screens)

Supported since API version 18, the **ArcButton** component represents an arc button. It is recommended for circular screens. It offers various button styles, such as emphasized, normal, and warning, tailored for users. For details, see [ArcButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton).

#### Creating a Button

To create an **ArcButton** component, use the following:

```
ArcButton({
  options: new ArcButtonOptions({
    label: 'OK',
    position: ArcButtonPosition.TOP_EDGE,
    styleMode: ArcButtonStyleMode.EMPHASIZED_LIGHT,
  // ···
  })
})
```

[label](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions): sets the text displayed on the button.

[position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions): sets the position of the button.

[styleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions): sets the style of the button.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/WjwpgW1NQHOa9M-6Jd7_jQ/en-us_image_0000002800269156.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=5030A4950BCB6FA5FD36414AE2F5175550C3A8C271CEFAF526E59FC0FD831C54)

#### Setting the Button Type

The **ArcButton** component offers two types: top arc button and bottom arc button. Use the [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions) attribute to set the position.

- Bottom arc button (default type)
  Set [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions) to **ArcButtonPosition.BOTTOM_EDGE**.
  ```
  ArcButton({
    options: new ArcButtonOptions({
      label: 'OK',
      position: ArcButtonPosition.BOTTOM_EDGE,
      styleMode: ArcButtonStyleMode.EMPHASIZED_LIGHT,
    // ···
    })
  
  })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/UJYuURt7RFyVO_YU_3dOvg/en-us_image_0000002800109218.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=A09508D26E3A4FE3FD9199AFB456D4E92E8F34716CE6DE4ABF1DE3CD7C57BB6C)
- Top arc button
  Set [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions) to **ArcButtonPosition.TOP_EDGE**.
  ```
  ArcButton({
    options: new ArcButtonOptions({
      label: 'OK',
      position: ArcButtonPosition.TOP_EDGE,
      styleMode: ArcButtonStyleMode.EMPHASIZED_LIGHT,
    // ···
    })
  })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/h7nWPfuYQ4etrQSDlNAebg/en-us_image_0000002828549115.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED20F3A097E31480943A69F3BF95A736D18A186DF96A9E612AA9C7198C684F8C)

#### Customizing the Style

- Setting the background color
  Use the [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions) attribute to set the background color of the button.
  ```
  ArcButton({
    options: new ArcButtonOptions({
      label: 'OK',
      styleMode: ArcButtonStyleMode.CUSTOM,
      backgroundColor: ColorMetrics.resourceColor('#707070')
    })
  })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/W0wsD930Q1-hh2glH0415w/en-us_image_0000002828669041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B06D1B8B97FBBB3F6E5D8069946AAC7DFABF295FB9C59B8D5FDC66C1AD3E57B)
- Setting the font color
  Use the [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions) attribute to set the font color of the button.
  ```
  ArcButton({
    options: new ArcButtonOptions({
      label: 'OK',
      styleMode: ArcButtonStyleMode.CUSTOM,
      backgroundColor: ColorMetrics.resourceColor('#E84026'),
      fontColor: ColorMetrics.resourceColor('#707070')
    })
  })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/VvopTO54RWu6tjwFI4fTAQ/en-us_image_0000002800269158.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ADEC8FE525F2AAAA82BD3D2C36926A4CB387FB9CF2459073ACB8BAA0EECC6AB)
- Setting the shadow color
  Enable the button shadow using the [shadowEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions) attribute and set the shadow color using the [shadowColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton#arcbuttonoptions) attribute.
  ```
  ArcButton({
    options: new ArcButtonOptions({
      label: 'OK',
      shadowEnabled: true,
      shadowColor: ColorMetrics.resourceColor('#ffec1022')
    })
  })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/C_Xj1KU0T62ynF1lws-n2A/en-us_image_0000002800109220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=551C3C622300915B1FE89C8A7ECD774552593F0DD5655BA0E89D0689F2953035)

#### Adding Events

- Bind the onClick event to define custom behavior to be executed when the button is clicked.
  ```
  ArcButton({
    options: new ArcButtonOptions({
      label: 'OK',
    // ···
      onClick: () => {
        hilog.info(DOMAIN, TAG, 'ArcButton onClick');
      },
    })
  })
  ```
- Bind the onTouch event to define custom behavior to be executed when the button is touched.
  ```
  ArcButton({
    options: new ArcButtonOptions({
      label: 'OK',
    // ···
      onTouch: (event: TouchEvent) => {
        hilog.info(DOMAIN, TAG, 'ArcButton onTouch');
      }
    })
  
  })
  ```

#### Example

This example demonstrates a brightness settings screen where a slider displays the current brightness level at 30%. When the reset button is clicked, the brightness value is reset to the default value of 50%.

You are advised to run this example on a wearable for optimal display effects and it can also run on other devices. To run the example on a wearable, configure **wearable** under the [deviceTypes](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#devicetypes) tag in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) configuration file in the **src/main** directory.

```
"module": {
  // ...
  "deviceTypes": [
    "default",
    "wearable"
  ],
  // ...
}
```

```
import { LengthMetrics, LengthUnit, ArcButton, ArcButtonOptions, ArcButtonStyleMode } from '@kit.ArkUI';

const BRIGHT_NESS_VALUE = 30;
const BRIGHT_NESS_VALUE_DEFAULT = 50;

@Entry
@ComponentV2
struct BrightnessPage {
  @Local brightnessValue: number = BRIGHT_NESS_VALUE;
  private defaultBrightnessValue: number = BRIGHT_NESS_VALUE_DEFAULT;

  build() {
    RelativeContainer() {
      // Replace $r('app.string.Brightness') with the actual resource file. In this example, the value in the resource file is "Set brightness."
      Text($r('app.string.Brightness'))
        .fontColor(Color.White)
        .id('id_brightness_set_text')
        .fontSize(24)
        .margin({ top: 16 })
        .alignRules({
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })

      Text(`${this.brightnessValue} %`)
        .fontColor(Color.White)
        .id('id_brightness_min_text')
        .margin({ left: 16 })
        .alignRules({
          start: { anchor: '__container__', align: HorizontalAlign.Start },
          center: { anchor: '__container__', align: VerticalAlign.Center }
        })

      Slider({
        value: this.brightnessValue,
        min: 0,
        max: 100,
        style: SliderStyle.InSet
      })
        .blockColor('#191970')
        .trackColor('#ADD8E6')
        .selectedColor('#4169E1')
        .width(150)
        .id('id_brightness_slider')
        .margin({ left: 16, right: 16 })
        .onChange((value: number, mode: SliderChangeMode) => {
          this.brightnessValue = value;
        })
        .alignRules({
          center: { anchor: 'id_brightness_min_text', align: VerticalAlign.Center },
          start: { anchor: 'id_brightness_min_text', align: HorizontalAlign.End }
        })

      ArcButton({
        options: new ArcButtonOptions({
          // Replace $r('app.string.Reset') with the actual resource file. In this example, the value in the resource file is "Reset."
          label: $r('app.string.Reset'),
          styleMode: ArcButtonStyleMode.EMPHASIZED_LIGHT,
          fontSize: new LengthMetrics(19, LengthUnit.FP),
          onClick: () => {
            this.brightnessValue = this.defaultBrightnessValue;
          }
        })
      })
        .alignRules({
          middle: { anchor: '__container__', align: HorizontalAlign.Center },
          bottom: { anchor: '__container__', align: VerticalAlign.Bottom }
        })
    }
    .height('100%')
    .width('100%')
    .backgroundColor(Color.Black)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/2T7H9pkGQImN0oLgrycU1A/en-us_image_0000002828549117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=998205D378547F7FAFAF287DC61FA52C5AF98B509A9D97B8EFEF060FA74EEC54)
