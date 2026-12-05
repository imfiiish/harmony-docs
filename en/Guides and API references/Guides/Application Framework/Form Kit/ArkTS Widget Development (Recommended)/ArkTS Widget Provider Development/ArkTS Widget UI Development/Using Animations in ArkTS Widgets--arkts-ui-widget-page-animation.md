---
title: "Using Animations in ArkTS Widgets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-page-animation
fileName: arkts-ui-widget-page-animation
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development > ArkTS Widget UI Development"
updated: "2026-12-02 11:51:38"
---
# Using Animations in ArkTS Widgets

To make your ArkTS widgets more engaging, you can apply animations to them, including [explicit animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation), [property animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), and [component transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component). Pay attention to the following restrictions when using animations in ArkTS widgets.

**Table 1** Restrictions on animation parameters

| Name | Description | Restriction |
| --- | --- | --- |
| duration | Animation playback duration. | The maximum animation playback duration is 2000 milliseconds. If a value greater than 2000 milliseconds is set, the animation duration remains 2000 milliseconds. **Note:** Before API version 26.0.0, the maximum animation playback duration is 1000 milliseconds. |
| tempo | Animation playback speed. | Do not set this parameter in the widget. Use the default value **1**. |
| delay | Animation delay duration, in ms. | Do not set this parameter in the widget. Use the default value **0**. |
| iterations | Number of times that the animation is played. | Do not set this parameter in the widget. Use the default value **1**. |

Static widgets do not support animations.

#### Component Animation

The following sample code uses the [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty) API to implement the animation effect of button rotation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/FQd8eeA2SzqqXV5vHhReNg/en-us_image_0000002800109688.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=781CF587F36AF1485775367AF65709A12CA1FBB2611267C085E800CCFF338700)

```
@Entry
@Component
struct AnimationCard {
  @State rotateAngle: number = 0;

  build() {
    Row() {
      Button('change rotate angle')
        .height('20%')
        .width('90%')
        .margin('5%')
        .onClick(() => {
          this.rotateAngle = (this.rotateAngle === 0 ? 90 : 0);
        })
        .rotate({ angle: this.rotateAngle })
        .animation({
          curve: Curve.EaseOut,
          playMode: PlayMode.Normal,
        })
    }.height('100%')
     .alignItems(VerticalAlign.Center)
  }
}
```

#### Transition Animation

The following sample code uses the [transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component) API to implement the animation effect of image appearance and disappearance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/-uQ9NFAhQAGZHH01U6gcJA/en-us_image_0000002828549581.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB53B00BC60DFCF1F1675689620E2AC7B25B7134A2EAE0012B21041DD3130B9)

```
// entry/src/main/ets/widget/pages/TransitionEffectExample1.ets
@Entry
@Component
struct TransitionEffectExample1 {
  @State flag: boolean = true;
  @State show: string = 'show';

  build() {
    Column() {
      Button(this.show).width(80).height(30).margin(30)
        .onClick(() => {
          // Tap the button to show or hide the image.
          if (this.flag) {
            this.show = 'hide';
          } else {
            this.show = 'show';
          }
          this.flag = !this.flag;
        })
      if (this.flag) {
        // Apply the same transition effect to the appearance and disappearance of the image.
        // When the image appears, it changes from the state where the opacity is 0 and the rotation angle is 180° around the z-axis to the state where the opacity is 1 and the rotation angle is 0°. The durations of the opacity and rotation animations are both 1000 ms.
        // When the image disappears, it changes from the state where the opacity is 1 and the rotation angle is 0° to the state where the opacity is 0 and the rotation angle is 180° around the z-axis. The durations of the opacity and rotation animations are both 1000 ms.
        // Replace $r('app.media.testImg') with the image resource file you use.
        Image($r('app.media.testImg')).width(200).height(200)
          .transition(TransitionEffect.OPACITY.animation({ duration: 1000, curve: Curve.Ease }).combine(
            TransitionEffect.rotate({ z: 1, angle: 180 })
          ))
      }
    }.width('100%')
  }
}
```
