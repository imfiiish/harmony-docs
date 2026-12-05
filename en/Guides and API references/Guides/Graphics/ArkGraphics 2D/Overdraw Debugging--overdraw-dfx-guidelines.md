---
title: "Overdraw Debugging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/overdraw-dfx-guidelines
fileName: overdraw-dfx-guidelines
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D"
updated: "2026-12-02 11:47:06"
---
# Overdraw Debugging

When an app page layout is deeply nested, the drawing instructions of some components may be partially or completely covered by those of other components during rendering, resulting in redundant consumption of CPU, GPU, and other computing resources. This situation, where pixels on a screen are drawn multiple times, is called overdraw. You can use the overdraw debugging commands provided by the system to identify the locations and hierarchy of components that cause overdraw, thereby reducing the rendering load of the app.

This topic describes how to use the overdraw debugging feature and how to reduce overdraw.

#### Enabling or Disabling Overdraw Debugging

You can use the shell commands to enable or disable the overdraw debugging feature.

- Prerequisites: Developer mode is enabled.
- Enable overdraw debugging.
  ```
  param set debug.graphic.overdraw true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/XX2byEvvTEmRgjVNz2ph7g/en-us_image_0000002800110116.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8128AE92199F66BDE471B544607FC250ED0F624E0B7663F2B93BC2AB33A5E3DD)
- Disable overdraw debugging.
  ```
  param set debug.graphic.overdraw false
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/KhNHPn-FT8-1hJ7L4fZWwg/en-us_image_0000002828550013.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8B96C38AFDAB229B079E7D68874F8756298E93E34D22A1D31D9F3419959CC8A)
- Check whether overdraw debugging is enabled.
  The value **true** means that the feature is enabled, and **false** means the opposite.
  ```
  param get debug.graphic.overdraw
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/Ozon70DaSDuwZrrsZ2_D7g/en-us_image_0000002828669939.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3EFFEF3DB2337684D5020CCE0003D4D343BC9EAE964C37F4B37CAF5C5F45371)

#### Analyzing Overdrawn Components

After you enable overdraw debugging and open an application UI, overdrawn pixels are highlighted by boxes with different colors. A deeper color represents a higher level of overdraw. The mapping is as follows:

- Original color: No overdraw.
- Blue-purple: Overdraw occurs once.
- Green: Overdraw occurs twice.
- Light red: Overdraw occurs three times.
- Dark red: Overdraw occurs four times or more.

The following is a sample application with redundant background color nesting.

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World'

  build() {
    Row() {
      Column() {
        Column() {
          Column() {
            Column() {
              Column() {
                Text("Hello World")
              }
              .width('80%')
              .height('80%')
              .backgroundColor(Color.White)
            }
            .width('80%')
            .height('80%')
            .backgroundColor(Color.White)
          }
          .width('80%')
          .height('80%')
          .backgroundColor(Color.White)
        }
        .width('80%')
        .height('80%')
        .backgroundColor(Color.White)
      }
      .width('80%')
    }
    .height('80%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/UpeYgYC3SiGRq11_gh7xuw/en-us_image_0000002800270054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C16E9B9BE9B19A0C53D792F1701803BFB97CBD58B071D21FE2154E32E37AE08)

The figure above shows the UI when the overdraw debugging feature is enabled.

From the **Text** component **Hello World**, the **Column** components from inside to outside are displayed in dark red, light red, green, blue-purple, and original color. This indicates that the background of each **Column** component is rendered multiple times as the nesting depth increases.

The system UI (such as the status bar and sidebar) is also displayed in a different color. This is a normal phenomenon.

#### Reducing Overdraw

The debugging feature helps you find overdraw problems on the application UI. To reduce overdraw, you are advised to use the following methods:

- Use the visibility control or the if-else statement to reduce redundant components.
- Reduce drawing instructions on components that are completely blocked, such as the background color and component content.
- Use the flattened layout to reduce the nesting depth. For example, combine layout components with similar sizes and functions into one component.
