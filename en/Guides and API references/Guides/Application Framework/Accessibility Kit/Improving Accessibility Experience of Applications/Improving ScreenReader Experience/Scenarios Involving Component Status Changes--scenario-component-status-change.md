---
title: "Scenarios Involving Component Status Changes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-component-status-change
fileName: scenario-component-status-change
lang: en
section: "Guides and API references > Guides > Application Framework > Accessibility Kit > Improving Accessibility Experience of Applications > Improving ScreenReader Experience"
updated: "2026-12-02 11:51:17"
---
# Scenarios Involving Component Status Changes

#### Development Examples

As shown in the following figure, the play/pause button has two states. The information annotated to the button should change along with the button state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/92xQTkzKRdiOpyNJnFsYHw/en-us_image_0000002800268598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130413Z&HW-CC-Expire=31536000000&HW-CC-Sign=1461D4B37A0B67D93FAC6B9FA184F61CEF479F9E5ED446BA92354488B13B2DA1)

```
import { PromptAction } from "@kit.ArkUI"

const RESOURCE_STR_PLAY = $r('app.media.play') // This is an image resource. Replace it with a local one.
const RESOURCE_STR_PAUSE = $r('app.media.pause') // This is an image resource. Replace it with a local one.

@Entry
@Component
export struct Rule_2_1_11 {
  title: string = 'Rule 2.1.8'
  @State isPlaying: boolean = true
  uiContext: UIContext = this.getUIContext();
  promptAction: PromptAction = this.uiContext.getPromptAction();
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
                this.promptAction.showToast({
                  message :this.isPlaying ? "Play" : "Pause"
                })
                this.isPlaying = !this.isPlaying
                if (this.isPlaying) {
                  this.play()
                } else {
                  this.pause()
                }
              })
              .accessibilityText(this.isPlaying ? 'Pause' : 'Play') // Set the annotation information of the accessibility framework.
          }
        }
        .width('100%')
        .height('100%')
        .backgroundColor(Color.White)
      }
    }.title(this.title)
  }
}
```
