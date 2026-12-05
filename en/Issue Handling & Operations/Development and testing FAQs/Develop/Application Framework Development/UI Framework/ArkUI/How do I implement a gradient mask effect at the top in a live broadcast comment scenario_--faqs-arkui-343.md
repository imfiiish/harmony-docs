---
title: "How do I implement a gradient mask effect at the top in a live broadcast comment scenario?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-343
fileName: faqs-arkui-343
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I implement a gradient mask effect at the top in a live broadcast comment scenario?

1. Use overlay to add a mask on the current component.
2. Use linearGradient to set the color gradient effect.
3. Use blendMode to blend the current layer with the list.

The sample code is as follows:

```
@Entry
@Component
struct MaskDemo {
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];

  @Builder
  createOverlayBuilder() {
    Stack()
      .height('100%')
      .width('100%')
      .linearGradient({
        direction: GradientDirection.Bottom, // Gradient direction
        colors: [['#00FFFFFF', 0.0], ['#FFFFFFFF',
          0.3]] // When the proportion of elements at the end of the array is less than 1, it satisfies the repeated shading effect
      })
      .blendMode(BlendMode.DST_IN, BlendApplyType.OFFSCREEN)// Implement a top gradient mask effect using the DST_IN blending mode.
      .hitTestBehavior(HitTestMode.None)
  }

  build() {
    Column() {
      List({ space: 20, initialIndex: 0 }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text(item.toString())
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
          .onClick(() => {
            console.log('is click');
          })
        }, (item: string) => item)
      }
      .width('90%')
      .height('100%')
      .scrollBar(BarState.Off)
      .overlay(this.createOverlayBuilder())
      .blendMode(BlendMode.SRC_OVER, BlendApplyType.OFFSCREEN)
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
  }
}
```

The figure below shows the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/XOyFKxu8Rge_TvotU3ioQg/en-us_image_0000002229604397.png?HW-CC-KV=V1&HW-CC-Date=20261205T130712Z&HW-CC-Expire=31536000000&HW-CC-Sign=B830EFD82623401238FDFB45B1BCC46FEB6366F318B68423A9665F0584B1D292)
