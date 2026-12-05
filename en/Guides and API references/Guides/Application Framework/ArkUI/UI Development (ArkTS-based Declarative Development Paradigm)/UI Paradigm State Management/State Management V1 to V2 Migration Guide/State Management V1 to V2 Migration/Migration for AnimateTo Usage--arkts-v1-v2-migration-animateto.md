---
title: "Migration for AnimateTo Usage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-v2-migration-animateto
fileName: arkts-v1-v2-migration-animateto
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > State Management V1 to V2 Migration Guide > State Management V1 to V2 Migration"
updated: "2026-12-02 11:52:38"
---
# Migration for AnimateTo Usage

During the migration of state management from V1 to V2, if you need to modify state variables before executing an animation with [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto), you can refer to the adaptation solution in this document.

#### Redefining the Initial State Before Executing an Animation

**V1 implementation code**:

```
@Entry
@Component
struct Index {
  @State w: number = 50; // Width.
  @State h: number = 50; // Height.
  @State message: string = 'Hello';

  build() {
    Column() {
      Button('change size')
        .margin(20)
        .onClick(() => {
          // Values are changed additionally before the animation is executed.
          this.w = 100;
          this.h = 100;
          this.message = 'Hello World';
          this.getUIContext().animateTo({
            duration: 1000
          }, () => {
            this.w = 200;
            this.h = 200;
            this.message = 'Hello ArkUI';
          })
        })
      Column() {
        Text(`${this.message}`)
      }
      .backgroundColor('#ff17a98d')
      .width(this.w)
      .height(this.h)
    }
  }
}
```

Expected animation effect: The green rectangle changes from 100 x 100 to 200 x 200, and the string changes from **Hello World** to **Hello ArkUI**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/H2gUYrQ_T_WBgO68ksKvBg/en-us_image_0000002800268764.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4F7E4CC8CFA6AA3DB99397A8FB1E2CAB8E9583392B13280F159D471F16DB9A4)

**Migration from V1 to V2**

```
@Entry
@ComponentV2
struct Index {
  @Local w: number = 50; // Width.
  @Local h: number = 50; // Height.
  @Local message: string = 'Hello';

  build() {
    Column() {
      Button('change size')
        .margin(20)
        .onClick(() => {
          // Values are changed additionally before the animation is executed.
          this.w = 100;
          this.h = 100;
          this.message = 'Hello World';
          this.getUIContext().animateTo({
            duration: 1000
          }, () => {
            this.w = 200;
            this.h = 200;
            this.message = 'Hello ArkUI';
          })
        })
      Column() {
        Text(`${this.message}`)
      }
      .backgroundColor('#ff17a98d')
      .width(this.w)
      .height(this.h)
    }
  }
}
```

However, due to the current incompatibility between **animateTo** and state management V2's update mechanism, the additional modifications before the animation do not take effect. The actual animation effect is as follows: The green rectangle transitions from 50 x 50 to 200 x 200, and the text changes from **Hello** to **Hello ArkUI**, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/sJ4JNLqoQdOzOICeobr-qQ/en-us_image_0000002828668643.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF78511E1DFC6BAC5F306F04E85D3DF1BCCE99F525EC679ED0030A2ACDFC26E4)

#### Migration Solution

#### Migration Solution Before API Version 22

Before API version 22, you can use [animateToImmediately](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animatetoimmediately#animatetoimmediately) with **duration** set to **0** to apply the additional modifications and then execute the original animation to achieve the expected effect.

The complete code is as follows:

```
@Entry
@ComponentV2
struct Index {
  @Local w: number = 50; // Width.
  @Local h: number = 50; // Height.
  @Local message: string = 'Hello';

  build() {
    Column() {
      Button('change size')
        .margin(20)
        .onClick(() => {
          // Values are changed additionally before the animation is executed.
          this.w = 100;
          this.h = 100;
          this.message = 'Hello World';
          animateToImmediately({
            duration: 0
          }, () => {
          })
          this.getUIContext().animateTo({
            duration: 1000
          }, () => {
            this.w = 200;
            this.h = 200;
            this.message = 'Hello ArkUI';
          })
        })
      Column() {
        Text(`${this.message}`)
      }
      .backgroundColor('#ff17a98d')
      .width(this.w)
      .height(this.h)
    }
  }
}
```

#### Migration Solution Since API Version 22

Since API version 22, you can use the [applySync API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-applysync-flushupdates-flushuiupdates) to achieve the expected display effect.

The principle is as follows: Use the **applySync** API to synchronously update the state variables changes in the closure function, and then execute the original animation to achieve the expected effect.

```
import { UIUtils } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local w: number = 50; // Width.
  @Local h: number = 50; // Height.
  @Local message: string = 'Hello';

  build() {
    Column() {
      Button('change size')
        .margin(20)
        .onClick(() => {
          // Values are changed additionally before the animation is executed.
          UIUtils.applySync(() => {
            this.w = 100;
            this.h = 100;
            this.message = 'Hello World';
          })
          this.getUIContext().animateTo({
            duration: 1000
          }, () => {
            this.w = 200;
            this.h = 200;
            this.message = 'Hello ArkUI';
          })
        })
      Column() {
        Text(`${this.message}`)
      }
      .backgroundColor('#ff17a98d')
      .width(this.w)
      .height(this.h)
    }
  }
}
```
