---
title: "Radio Button (Radio)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-radio-button
fileName: arkts-common-components-radio-button
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Buttons and Selections"
updated: "2026-12-02 11:50:52"
---
# Radio Button (Radio)

The **Radio** component allows users to select from a set of mutually exclusive options. Only one radio button in a given group can be selected at the same time. For details, see [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio).

#### Creating a Radio Button

A radio button is created using the **Radio** component with [RadioOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio#radiooptions). The following example demonstrates how to use the **value** and **group** properties in **RadioOptions**:

```
Radio(options: {value: string, group: string})
```

In this API, **value** indicates the name of the radio button, and **group** indicates the name of the group to which the radio button belongs. You can use the **checked** attribute to specify whether the radio button is selected. Setting it to **true** means that the radio button is selected. **false** means the opposite.

In addition, you can customize the style of the radio button for both the selected and unselected states.

```
Radio({ value: 'Radio1', group: 'radioGroup' })
  .checked(false)
Radio({ value: 'Radio2', group: 'radioGroup' })
  .checked(true)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/7b72e0jXQT-BqPW3ohAxgw/en-us_image_0000002828669043.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=39CB41CB20B6874AFF1301F8F30EB9A069AD810EAAF24FB16F624901CD3322D4)

#### Adding Events

The **Radio** component supports the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events). In addition, it can be bound to the **onChange** event to execute custom logic when the selection changes.

```
Radio({ value: 'Radio1', group: 'radioGroup' })
  .onChange((isChecked: boolean) => {
    if(isChecked) {
      // Action to perform.
      // ...
    }
  })
Radio({ value: 'Radio2', group: 'radioGroup' })
  .onChange((isChecked: boolean) => {
    if(isChecked) {
      // Action to perform.
      // ...
    }
  })
```

#### Example Scenario

In this example, the **Radio** components are used to switch between sound modes.

```
// xxx.ets
import { promptAction } from '@kit.ArkUI';

@Entry
@Component
export struct RadioExample {
  @State rst: promptAction.ShowToastOptions = { 'message': 'Ringing mode.' };
  @State vst: promptAction.ShowToastOptions = { 'message': 'Vibration mode.' };
  @State sst: promptAction.ShowToastOptions = { 'message': 'Silent mode.' };

  build() {
    // ...
      Row() {
        Column() {
          Radio({ value: 'Ringing', group: 'radioGroup' }).checked(true)
            .height(50)
            .width(50)
            .onChange(async (isChecked: boolean) => {
              if (isChecked) {
                try {
                  // Switch to ringing mode.
                  await this.getUIContext().getPromptAction().openToast(this.rst);
                } catch (err) {
                  console.error(`Failed to show toast: ${err.code}`);
                }
              }
            })
          Text('Ringing')
        }

        Column() {
          Radio({ value: 'Vibration', group: 'radioGroup' })
            .height(50)
            .width(50)
            .onChange(async (isChecked: boolean) => {
              if (isChecked) {
                try {
                  // Switch to vibration mode.
                  await this.getUIContext().getPromptAction().openToast(this.vst);
                } catch (err) {
                  console.error(`Failed to show toast: ${err.code}`);
                }
              }
            })
          Text('Vibration')
        }

        Column() {
          Radio({ value: 'Silent', group: 'radioGroup' })
            .height(50)
            .width(50)
            .onChange(async (isChecked: boolean) => {
              if (isChecked) {
                try {
                  // Switch to silent mode.
                  await this.getUIContext().getPromptAction().openToast(this.sst);
                } catch (err) {
                  console.error(`Failed to show toast: ${err.code}`);
                }
              }
            })
          Text('Silent')
        }
      }.height('100%').width('100%').justifyContent(FlexAlign.Center)
      // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/ssTqk7lHTs222OLNofW0DQ/en-us_image_0000002800269160.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=C869074554881BF00EABE1E17876C4C2925E8AF84F3CDD7EECB2D048540CF884)

Set independent group values for the Radio components on different Swiper pages to isolate and independently select the seasonal activity options.

```
// xxx.ets
@Entry
@Component
export struct RadioSwiperSample {
  // Index of the currently displayed page.
  @State currentIndex: number = 0;
  // Theme color of each page.
  private colors: string[] = ['#699eec', '#699eec', '#699eec'];
  // Title text of each page.
  private titles: string[] = ['Spring', 'Summer', 'Autumn'];
  // Name of the independent Radio group for each page. Radio groups on different pages do not affect each other.
  private groups: string[] = ['springGroup', 'summerGroup', 'autumnGroup'];
  // Independent options of each page.
  private options: string[][] = [
    ['Bloom', 'Spring outing', 'Kite'],
    ['Swim', 'Cool off', 'Watermelon'],
    ['Moon', 'Climb', 'Autumn outing']
  ];

  build() {
    // ...
      Column({ space: 16 }) {
        Text(`Current page: ${this.titles[this.currentIndex]}`)
          .fontSize(18)
          .fontWeight(FontWeight.Medium)

        // Each Swiper page contains an independent Radio group. After swiping to another page, the selected state of each page is not affected.
        Swiper() {
          ForEach(this.titles, (title: string, index: number) => {
            Column({ space: 16 }) {
              Text(title)
                .fontSize(48)
                .fontColor('#fff')
              // Radio group of the current page. The group name changes with the page and is independent of other pages.
              Row({ space: 24 }) {
                ForEach(this.options[index], (option: string) => {
                  Column() {
                    Radio({ value: option, group: this.groups[index] })
                    Text(option)
                      .fontSize(14)
                      .fontColor('#fff')
                      .margin({ top: 4 })
                  }
                })
              }
              .justifyContent(FlexAlign.Center)
            }
            .width('100%')
            .height(240)
            .justifyContent(FlexAlign.Center)
            .backgroundColor(this.colors[index])
            .borderRadius(16)
          })
        }
        .index(this.currentIndex)
        .indicator(true)
        .loop(false)
        .onChange((index: number) => {
          // Update the current page index when swiping to switch pages.
          this.currentIndex = index;
        })
      }
      .width('100%')
      .height('100%')
      .padding({ left: 16, right: 16 })
      .alignItems(HorizontalAlign.Center)
      // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/461l0_dtRVeH5MS43ugzsQ/en-us_image_0000002800109222.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DF12F1DBE1800937CCACF80EBFFF37C5E0965339057B0374C10953043E42A90)
