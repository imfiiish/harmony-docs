---
title: "Implementing Property Animation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-attribute-animation-apis
fileName: arkts-attribute-animation-apis
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Animation > Property Animation"
updated: "2026-12-02 11:51:35"
---
# Implementing Property Animation

Continuous visual effects on the UI resulting from changes to animatable properties are called property animations. As the most fundamental and intuitive type of animation, property animations form the core of UI animation systems. ArkUI provides three animation APIs to create these effects: [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto), [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), and [keyframeAnimateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-keyframeanimateto).

The property animation discussed in this section is not the narrowly defined [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), but rather a method of animating properties by specifying new end values for animatable properties.

| Animation API | Scope | Principle | Use Scenario |
| --- | --- | --- | --- |
| animateTo | UI changes caused by attribute changes within a closure. | A general-purpose function that animates the differences between the UI before the closure and the UI caused by state variable changes within the closure. Supports multiple calls and nesting. | Suitable for scenarios where multiple animatable properties share the same animation parameters, or where animation is triggered imperatively and explicitly. Scenarios requiring nested animations. To achieve a multi-segment looping animation effect, configure the **playMode** and **iterations** properties of [AnimateParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation#animateparam), or use **keyframeAnimateTo**. |
| animation | UI changes caused by attribute changes bound to a component through the attribute API. | A declarative property animation that detects changes to a component's animatable properties and automatically applies animation. Component API calls are executed from bottom to top, and **animation** only affects the attributes called above it. A component can set different **animation** parameters for multiple attributes based on the call order. | Suitable for scenarios where different animatable properties require different animation parameters, and for declarative approaches where animation is implicitly triggered upon attribute changes. |
| keyframeAnimateTo | Segmented property animation caused by property changes in multiple closures. | This API is a common function. It animates the difference between state variables in each closure and the previous state. This API supports multiple calls, but nesting is not recommended. | Multiple animations are applied to the same property sequentially. |

#### animateTo

```
animateTo(value: AnimateParam, event: () => void): void
```

In the [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto) API, **value** specifies the [AnimateParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation#animateparam) (including **duration** and **curve**). **event** is the closure function of the animation. The property animation generated due to variable changes in the closure follows the same animation parameters.

Directly using **animateTo** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface). To avoid this, obtain the [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) object using the [getUIContext()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-api#getuicontext) API and then call the [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto) API through this object.

```
import { curves } from '@kit.ArkUI';
@Entry
@Component
struct attrAnimateToDemo2 {
  @State animate: boolean = false;
  // Step 1: Declare related state variables.
  @State rotateValue: number = 0; // Rotation angle of component 1.
  @State translateX: number = 0; // Offset of component 2
  @State opacityValue: number = 1; // Opacity of component 2.

  // Step 2: Set the declared state variables to the related animatable property APIs.
  build() {
    Row() {
      // Component 1
      Column() {
      }
      .rotate({ angle: this.rotateValue })
      .backgroundColor('#317AF7')
      .justifyContent(FlexAlign.Center)
      .width(100)
      .height(100)
      .borderRadius(30)
      .onClick(() => {
        this.getUIContext()?.animateTo({ curve: curves.springMotion() }, () => {
          this.animate = !this.animate;
          // Step 3: Change the state variables in the closure to update the UI.
          // You can write any logic that can change the UI, such as array adding and visibility control. The system detects the differences between the new UI and the previous UI and adds animations for the differences.
          // The rotate property of component 1 is changed. Therefore, a rotate animation is added to component 1.
          this.rotateValue = this.animate ? 90 : 0;
          // The opacity property of component 2 is changed. Therefore, an opacity animation is added to component 2.
          this.opacityValue = this.animate ? 0.6 : 1;
          // The translate property of component 2 is changed. Therefore, a translate animation is added to component 2.
          this.translateX = this.animate ? 50 : 0;
        })
      })

      // Component 2
      Column() {
      }
      .justifyContent(FlexAlign.Center)
      .width(100)
      .height(100)
      .backgroundColor('#D94838')
      .borderRadius(30)
      .opacity(this.opacityValue)
      .translate({ x: this.translateX })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/Fy-0-lDsTH6c9n8W0A2QNw/en-us_image_0000002828669151.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8AB52669FA831818A4D0A701EA937701BE5D8E9385627C4D4162549C1250448)

#### animation

Compared with the animateTo API, which requires property modifications to be encapsulated in a closure for execution, the [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty) API does not require a closure. Instead, it can be directly added after the animatable property to be animated. The animation API automatically applies property animations whenever it detects changes to the bound animatable property, whereas animateTo requires that the animatable property's value be changed within the animation closure to generate the animation.

```
import { curves } from '@kit.ArkUI';
@Entry
@Component
struct attrAnimationDemo3 {
  @State animate: boolean = false;
  // Step 1: Declare related state variables.
  @State rotateValue: number = 0; // Rotation angle of component 1.
  @State translateX: number = 0; // Offset of component 2
  @State opacityValue: number = 1; // Opacity of Component 1 and Component 2.

  // Step 2: Set the declared state variables to the related animatable property APIs.
  build() {
    Row() {
      // Component 1
      Column() {
      }
      .opacity(this.opacityValue)
      .rotate({ angle: this.rotateValue })
      // Step 3: Enable property animation.
      .animation({ curve: curves.springMotion() })
      .backgroundColor('#317AF7')
      .justifyContent(FlexAlign.Center)
      .width(100)
      .height(100)
      .borderRadius(30)
      .onClick(() => {
        this.animate = !this.animate;
        // Step 4: Change the state variables in the closure to update the UI.
        // You can write any logic that can change the UI, such as array adding and visibility control. The system detects the differences between the new UI and the previous UI and adds animations for the differences.
        // The rotate property of component 1 is changed. Therefore, a rotate animation is added to component 1.
        this.rotateValue = this.animate ? 90 : 0;
        // The translate property of component 2 is changed. Therefore, a translate animation is added to component 2.
        this.translateX = this.animate ? 50 : 0;
        // The opacity attribute of Component 1 and Component 2 changes, so an opacity animation is added to them.
        this.opacityValue = this.animate ? 0.6 : 1;
      })

      // Component 2
      Column() {
      }
      .justifyContent(FlexAlign.Center)
      .width(100)
      .height(100)
      .backgroundColor('#D94838')
      .borderRadius(30)
      .opacity(this.opacityValue)
      .translate({ x: this.translateX })
      .animation({ curve: curves.springMotion() })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/lHIGxNIyQUO3lozjCAi_NQ/en-us_image_0000002800269268.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3652BDFF9FA8252D51DB5B482C3C40761DB730B29C32CEC4A58BFD790C924D1)

#### keyframeAnimateTo

```
keyframeAnimateTo(param: KeyframeAnimateParam, keyframes: Array<KeyframeState>): void
```

In the [keyframeAnimateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-keyframeanimateto) API, the first parameter [KeyframeAnimateParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-keyframeanimateto#keyframeanimateparam) is the overall parameter of the keyframe animation (including the **delay**, **iterations**, **onFinish**, and **expectedFrameRateRange**). The second parameter is an array. Each item indicates the animation behavior in a keyframe. The animation parameters (including **duration** and **curve**) of each animation can be controlled separately.

If there are multiple animations for the same attribute, you can create a new animation in the end callback. However, the implementation is complex, and it takes time to create a new animation each time, which may cause frame freezing. Keyframe animations are more suitable for this scenario.

This example demonstrates how to set the keyframe animation using **keyframeAnimateTo**.

```
@Entry
@Component
struct KeyframeAnimateToDemo {
  // Step 1: Declare related state variables.
  @State rotateValue: number = 0; // Rotation angle of component 1.
  @State translateX: number = 0; // Offset of component 2
  @State opacityValue: number = 1; // Opacity of component 2.
  // Step 2: Set the declared state variables to the related animatable property APIs.
  build() {
    Row() {
      // Component 1
      Column() {
      }
      .rotate({ angle: this.rotateValue })
      .backgroundColor('#317AF7')
      .justifyContent(FlexAlign.Center)
      .width(100)
      .height(100)
      .borderRadius(30)
      .onClick(() => {
        // Step 3: Call the keyframeAnimateTo API.
        this.getUIContext()?.keyframeAnimateTo({
          iterations: 1
        }, [
          {
            // The first keyframe animation lasts 800 ms. Component 1 rotates 90 degrees clockwise, the opacity of component 2 changes from 1 to 0.6, and the translate of component 2 moves from 0 to 50.
            duration: 800,
            event: () => {
              this.rotateValue = 90;
              this.opacityValue = 0.6;
              this.translateX = 50;
            }
          },
          {
            // The second keyframe animation lasts 500 ms. Component 1 rotates 90 degrees counterclockwise back to 0 degrees, the opacity of component 2 changes from 0.6 to 1, and the translate of component 2 moves from 50 to 0.
            duration: 500,
            event: () => {
              this.rotateValue = 0;
              this.opacityValue = 1;
              this.translateX = 0;
            }
          }
        ]);
      })
      // Component 2
      Column() {
      }
      .justifyContent(FlexAlign.Center)
      .width(100)
      .height(100)
      .backgroundColor('#D94838')
      .borderRadius(30)
      .opacity(this.opacityValue)
      .translate({ x: this.translateX })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/SvfjJqmoROirz-zNFHBhNw/en-us_image_0000002800109330.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=361E8C303C66CDE639556003DC6190C5CE9E2E5AB3BEBB4FBFDF2DC905A69F32)

- When an animation is applied to the position or size change of a component, as layout measurement is involved, performance overheads are high. To reduce performance overheads, use the [scale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#scale) attribute instead, whose value change does not involve layout re-measurement. This practice is applicable where the component position and size change continuously, for example, where the component size changes as a response to gestures.
- Apply property animations only to consistently visible components. For those components whose visibility may change, use the [transition animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-transition-overview).
- Avoid using end callbacks with property animations. Property animations are applied to states that have occurred. As such, you do not need to process the end logic. If end callbacks are needed, be sure to correctly handle the data management for continuous operations.
- If transition animations are disabled in Developer options, or if the UIAbility switches from the foreground to the background, the end callback will be triggered immediately. It is recommended that you verify these scenarios and avoid placing timing-sensitive logic in this callback.
