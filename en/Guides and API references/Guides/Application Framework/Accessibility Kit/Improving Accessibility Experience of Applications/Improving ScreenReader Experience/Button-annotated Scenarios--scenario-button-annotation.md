---
title: "Button-annotated Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-button-annotation
fileName: scenario-button-annotation
lang: en
section: "Guides and API references > Guides > Application Framework > Accessibility Kit > Improving Accessibility Experience of Applications > Improving ScreenReader Experience"
updated: "2026-12-02 11:50:08"
---
# Button-annotated Scenarios

#### Scenario Design

You must give annotations for any touchable button that is not a **Text** component, including the virtual button area in user-defined components. Otherwise, users may fail to implement corresponding functions. When annotating such components, ensure that the annotation text does not contain strings such as the component type and the prompt like "Open via one-finger double tap." Screen Reader automatically appends the annotation text based on the component type, component status, and enabled status of **Beginner's Guide**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/XKR-kJhpRZ-P8-2-weAUAw/en-us_image_0000002828668477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130413Z&HW-CC-Expire=31536000000&HW-CC-Sign=14B9484A33BB61306DE08ABD191F96F2264E5FE837BD3618DFD132578CF663F9)

#### Development Examples

In the following code, the annotation information of the **Image** component (actually the play/pause button) is provided by setting **accessibilityText**:

```
const RESOURCE_STR_PLAY = $r('app.media.play')
const RESOURCE_STR_PAUSE = $r('app.media.pause')

@Entry
@Component
export struct Rule_2_1_5 {
  title: string = 'Rule 2.1.5'
  @State isPlaying: boolean = false
  play() {
    // play audio file
  }

  pause() {
    // pause playing of audio file
  }

  build() {
    NavDestination() {
      Column() {
        Flex({
          direction: FlexDirection.Column,
          alignItems: ItemAlign.Center,
          justifyContent: FlexAlign.Center,
        }) {
          Row() {
            Image(this.isPlaying ? RESOURCE_STR_PAUSE : RESOURCE_STR_PLAY)
              .width(50)
              .height(50)
              .onClick(() => {
                this.isPlaying = !this.isPlaying
                if (this.isPlaying) {
                  this.play()
                } else {
                  this.pause()
                }
              })
              .accessibilityRole(BUTTON_TYPE)
              .accessibilityText(this.isPlaying ? 'Pause' : 'Play') // Set the annotation information.
            Text('Good_morning.mp3')
              .margin({
                left: 10
              })
          }
        }
        .width('100%')
        .height('100%')
        .backgroundColor(Color.White)
      }
    }
    .title(this.title)
  }
}
```
