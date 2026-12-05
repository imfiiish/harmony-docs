---
title: "Toggle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-switch
fileName: arkts-common-components-switch
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Buttons and Selections"
updated: "2026-12-02 11:51:02"
---
# Toggle

The **Toggle** component provides a clickable element in the check box, button, or switch type, typically used to switch between two states. For details, see [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle).

#### Creating a Toggle

A toggle is created using [ToggleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle#toggleoptions18). The syntax is as follows:

```
Toggle(options: { type: ToggleType, isOn?: boolean })
```

In the preceding syntax, ToggleType indicates the toggle type, which can be Button, Checkbox, or Switch, and isOn indicates the state of the toggle.

Since API version 11, the default style of the **Checkbox** component is changed from rounded square to circle.

The API can be called in either of the following ways:

- Create a toggle that does not contain child components.
  This can be achieved by calling the API with **ToggleType** set to **Checkbox** or **Switch**.
  ```
  Toggle({ type: ToggleType.Checkbox, isOn: false }).id('toggle1') // Replace the value of id with the actual ID.
  Toggle({ type: ToggleType.Checkbox, isOn: true }).id('toggle2') // Replace the value of id with the actual ID.
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/mthxGE3JT2Od-O2kbYN1fQ/en-us_image_0000002828549119.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=D31B87AD8B2717439B64CB9EC6CE690A9EE335C4FF1D30DF980B994A32591A7A)
  ```
  Toggle({ type: ToggleType.Switch, isOn: false }).id('toggle3') // Replace the value of id with the actual ID.
  Toggle({ type: ToggleType.Switch, isOn: true }).id('toggle4') // Replace the value of id with the actual ID.
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/a0l_82c-TXyuitAoEnCO-w/en-us_image_0000002828669045.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=00D6827E37E83F3839ED98EBC82F328E0E5825B26208B7DAE6B6F78FDC0B9A51)
- Create a toggle that contains a child component.
  When **ToggleType** is set to **Button**, only one child component is allowed. If the child component has text set, the text content is displayed on the button.
  ```
  Toggle({ type: ToggleType.Button, isOn: false }) {
    Text('status button')
      .fontColor('#182431')
      .fontSize(12)
  }.width(100).id('toggle5') // Replace the value of id with the actual ID.
  
  Toggle({ type: ToggleType.Button, isOn: true }) {
    Text('status button')
      .fontColor('#182431')
      .fontSize(12)
  }.width(100).id('toggle6') // Replace the value of id with the actual ID.
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/NdrQtjIUS2eMpCruOlRqFg/en-us_image_0000002800269162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=67C59CDC9DAB1A0F90383710478D39293892D45ACD2AFABA24908106DADFC9BB)

#### Setting Styles

- Use the **selectedColor** attribute to set the background color of the toggle for when it is turned on.
  ```
    Toggle({ type: ToggleType.Button, isOn: true }) {
      Text('status button')
        .fontColor('#182431')
        .fontSize(12)
    }.width(100)
    .selectedColor(Color.Pink)
  // ···
  
    Toggle({ type: ToggleType.Checkbox, isOn: true })
      .selectedColor(Color.Pink)
      // ···
    Toggle({ type: ToggleType.Switch, isOn: true })
      .selectedColor(Color.Pink)
      // ···
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/LD2J5DH3R_yi7YUhLsuCFg/en-us_image_0000002800109224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=04385D502E38E01C1708F4F11D0AE927AD30BCAC2711BE539D49CBC6CC07D8CE)
- Use the **switchPointColor** attribute to set the color of the circular slider. This attribute is valid only when **type** of the toggle is set to **ToggleType.Switch**.
  ```
  Toggle({ type: ToggleType.Switch, isOn: false })
    .switchPointColor(Color.Pink)
    // ···
  Toggle({ type: ToggleType.Switch, isOn: true })
    .switchPointColor(Color.Pink)
    // ···
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/GpYvHRw6SdSUJrVH2JXRNA/en-us_image_0000002828549121.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=88B2A4652DD99956DAEDDA26B34843A29185186DDBCE4AADECBEB04726DE2E11)

#### Adding Events

The **Toggle** component supports the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events). In addition, it can be bound to the **onChange** event so that it responds with custom behavior after being turned on or off.

```
Toggle({ type: ToggleType.Switch, isOn: false })
  .onChange((isOn: boolean) => {
    if(isOn) {
      // Operation
      // ···
    }
  })
```

#### Example Scenario

In this example, the **Toggle** component is used to enable or disable Bluetooth.

```
// xxx.ets
import { promptAction } from '@kit.ArkUI';

@Entry
@Component
export struct ToggleSample {
  @State message: string = 'off';
  pathStack: NavPathStack = new NavPathStack();

  build() {
    NavDestination() {
      Column({ space: 8 }) {
        Column({ space: 8 }) {
          Text('Bluetooth Mode: ' + this.message)
            .id('message')
          Row() {
            Text('Bluetooth')
            Blank()
            Toggle({ type: ToggleType.Switch })
              .id('toggle') // Replace the value of id with the actual ID.
              .onChange((isOn: boolean) => {
                if (isOn) {
                  this.message = 'on';
                  promptAction.openToast({ 'message': 'Bluetooth is on.' });
                } else {
                  this.message = 'off';
                  promptAction.openToast({ 'message': 'Bluetooth is off.' });
                }
              })
          }.width('100%')
        }
        .alignItems(HorizontalAlign.Start)
        .backgroundColor('#fff')
        .borderRadius(12)
        .padding(12)
        .width('100%')
      }
      .width('100%')
      .height('100%')
      .padding({ left: 12, right: 12 })
    }
    .backgroundColor('#f1f2f3')
    // Replace $r('app.string.ToggleCaseExample_title') with the actual resource file. In this example, the value in the resource file is "Bluetooth."
    .title($r('app.string.ToggleCaseExample_title'))
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/Mp7IxEs3T9Wb_4AxPmPeiw/en-us_image_0000002828669047.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E0E3D2D02EBDB5AEC2745BAFF4BCAEFC1EADF4ECA0C55C83B8EBE901F5E0AB2)
