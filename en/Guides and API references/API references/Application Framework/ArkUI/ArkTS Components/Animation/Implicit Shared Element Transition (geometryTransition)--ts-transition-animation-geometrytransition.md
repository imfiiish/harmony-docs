---
title: "Implicit Shared Element Transition (geometryTransition)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-geometrytransition
fileName: ts-transition-animation-geometrytransition
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Animation"
updated: "2026-12-02 11:57:43"
---
# Implicit Shared Element Transition (geometryTransition)

**geometryTransition** is used to create a smooth, seamless transition between views. By specifying the frame and position of the in and out components through **geometryTransition**, you can create a spatial linkage between the transition effects (such as opacity and scale) defined through the **transition** mechanism. In this way, you can guide the visual focus from the previous view (out component) to the new view (in component).

The initial APIs of this module are supported since API version 7 and effective since API version 10. Updates will be marked with a superscript to indicate their earliest API version.

For the settings to take effect, [geometryTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-geometrytransition) must be used together with [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto). The animation duration and curve follow the settings in [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto). [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty) is not supported.

#### geometryTransition

geometryTransition(id: string): T

Implements an implicit shared element transition.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Atomic service API**: This API can be used in atomic services since API version 11.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | ID used to set up a binding relationship. Setting **id** to an empty string clears the binding relationship. The value can be changed to re-establish the binding relationship. One ID can be bound to only two components, which function as in and out components. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### geometryTransition11+

geometryTransition(id: string, options?: GeometryTransitionOptions): T

Implements an implicit shared element transition.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | ID used to set up a binding relationship. Setting **id** to an empty string clears the binding relationship. The value can be changed to re-establish the binding relationship. One ID can be bound to only two components, which function as in and out components. |
| options | [GeometryTransitionOptions](#geometrytransitionoptions11) | No | Settings of the implicit shared element transition. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### GeometryTransitionOptions11+

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Atomic service API**: This API can be used in atomic services since API version 12.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| follow | boolean | No | Yes | Whether to apply the animation to components that are always in the component tree. It is effective only in the **if** syntax. The value **true** means to apply the animation to components that are always in the component tree, and **false** means the opposite. Default value: **false** |

#### Example

```
// xxx.ets
@Entry
@Component
struct Index {
  @State isShow: boolean = false;

  build() {
    Stack({ alignContent: Alignment.Center }) {
      if (this.isShow) {
        // Customize the image resource path as needed.
        Image($r('app.media.pic'))
          .autoResize(false)
          .clip(true)
          .width(300)
          .height(400)
          .offset({ y: 100 })
          .geometryTransition("picture", { follow: false })
          .transition(TransitionEffect.OPACITY)
      } else {
        // geometryTransition is bound to a container. Therefore, a relative layout must be configured for the child components of the container.
        // The multiple levels of containers here are used to demonstrate passing of relative layout constraints.
        Column() {
          Column() {
            // Customize the image resource path as needed.
            Image($r('app.media.icon'))
              .width('100%').height('100%')
          }.width('100%').height('100%')
        }
        .width(80)
        .height(80)
        // geometryTransition synchronizes corner radius settings, but only for the bound component, which is the container in this example.
        // In other words, corner radius settings of the container are synchronized, and those of the child components are not.
        .borderRadius(20)
        .clip(true)
        .geometryTransition("picture")
        // transition ensures that the component is not destructed immediately when it exits. You can customize the transition effect.
        .transition(TransitionEffect.OPACITY)
      }
    }
    .onClick(() => {
      this.getUIContext().animateTo({ duration: 1000 }, () => {
        this.isShow = !this.isShow;
      });
    })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/ye9bgQYNTqeXuvXfKvXaNg/en-us_image_0000002800111494.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=01E1B482AAC6A69325E244C38F91DA40774B17C5D673F194A4A41CA82115E212)
