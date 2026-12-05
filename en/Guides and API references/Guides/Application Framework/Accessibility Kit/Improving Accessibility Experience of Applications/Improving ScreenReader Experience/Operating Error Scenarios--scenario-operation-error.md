---
title: "Operating Error Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-operation-error
fileName: scenario-operation-error
lang: en
section: "Guides and API references > Guides > Application Framework > Accessibility Kit > Improving Accessibility Experience of Applications > Improving ScreenReader Experience"
updated: "2026-12-02 11:51:20"
---
# Operating Error Scenarios

#### Scenario Design

For the operation errors (for example, network connection failure) or other warning information, you should use highlighted color to draw the user's attention and provide error messages and improvement methods in real time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/Woo3nrTAQZC9up7ZEtmNpA/en-us_image_0000002828668481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130413Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F58D23257F4C66CFB93CBB382803940B14E14DA89D731F94ACBFFEBBF6BF2A1)

#### Development Examples

The following is an example of broadcasting a network disconnection.

```
@Entry
@Component
export struct Rule_2_1_9 {
  title: string = 'Rule 2.1.9'

  build() {
    NavDestination() {
      Column() {
        Flex({
          direction: FlexDirection.Column,
          alignItems: ItemAlign.Center,
          justifyContent: FlexAlign.Center,
        }) {
          Row() {
            Text('Connection state').fontSize(30)
          }
          Row() {
            Radio({ value: 'Radio1', group: 'radioGroup' }).checked(true)
              .radioStyle({
                checkedBackgroundColor: Color.Red
              })
              .height(50)
              .width(50)
              .onChange((isChecked: boolean) => {
                console.log('Radio1 status is ' + isChecked)
              })
            Text('Connection interrupted').fontColor(Color.Red)
          }.width('80%')
          .accessibilityGroup(true) // Group the Radio and Text components as a single accessibility object.
        }
        .width('100%')
        .height('100%')
        .backgroundColor(Color.White)
      }
    }.title(this.title)
  }
}
```
