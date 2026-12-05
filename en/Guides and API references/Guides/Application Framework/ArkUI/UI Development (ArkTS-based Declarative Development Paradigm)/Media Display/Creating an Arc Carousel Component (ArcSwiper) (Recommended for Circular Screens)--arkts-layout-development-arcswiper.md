---
title: "Creating an Arc Carousel Component (ArcSwiper) (Recommended for Circular Screens)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-arcswiper
fileName: arkts-layout-development-arcswiper
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Media Display"
updated: "2026-12-02 11:50:52"
---
# Creating an Arc Carousel Component (ArcSwiper) (Recommended for Circular Screens)

**ArcSwiper** is an arc carousel component designed specifically for circular screens, allowing you to display content in an arc layout. For details, see [ArcSwiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper).

Before using the **ArcSwiper** component, import the **ArcSwiper** module in your code:

```
import {
  ArcSwiper,
  ArcSwiperAttribute,
  ArcDotIndicator,
  ArcDirection,
  ArcSwiperController
} from '@kit.ArkUI';
```

#### Setting the Navigation Point Indicator Style

**ArcSwiper** provides a default arc-shaped navigation point style, with the navigation points displayed centered below the **ArcSwiper**. You can customize the style of the arc-shaped navigation points using the [indicator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper#indicator) attribute.

Using the **indicator** attribute, you can set the direction of the arc-shaped navigation points and customize the colors of the points and the selected point.

- Example of using the navigation point indicator in its default style:
  ```
  ArcSwiper() {
    Text('0')
      .width(233)
      .height(233)
      .backgroundColor(Color.Gray)
      .textAlign(TextAlign.Center)
      .fontSize(30)
  
    Text('1')
      .width(233)
      .height(233)
      .backgroundColor(Color.Green)
      .textAlign(TextAlign.Center)
      .fontSize(30)
  
    Text('2')
      .width(233)
      .height(233)
      .backgroundColor(Color.Pink)
      .textAlign(TextAlign.Center)
      .fontSize(30)
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/SYyuD6AUT4ikr4hJBgATFg/en-us_image_0000002800109192.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1E0FF951DA6CED044BE2C953662AA6A233686D826B9736888E6C60BDB27E76D)
- Example of customizing the style of the navigation point indicator:
  In this example, the navigation dots are positioned at the 6 o'clock direction of the **ArcSwiper** component, with the dot color set to red and the selected point color set to blue.
  ```
  ArcSwiper() {
    // ···
  }
  .indicator(
    new ArcDotIndicator()
      .arcDirection(ArcDirection.SIX_CLOCK_DIRECTION) // Set the dots at the 6 o'clock direction.
      .itemColor (Color.Red) // Set the dot color to red.
      .selectedItemColor (Color.Blue) // Set the selected dot color to blue.
  )
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/oaKe-xd3Sv2sCXELfUZwFg/en-us_image_0000002828549089.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2D31E7E5C78C4D267608F49DCD919B579FEBC4DA0F4CDEB92D44B8062E15858)

#### Controlling Page Switching Modes

The **ArcSwiper** component supports four page switching modes: swiping with fingers, touching navigation points, rotating the digital crown, and using a controller. The following examples demonstrate how to use a controller and the digital crown to switch between pages.

- Using a controller to switch between pages
  ```
  // Import the ArcButton and ArcSwiper modules.
  import {
    ArcButton,
    ArcButtonOptions,
    ArcButtonStatus,
    ArcButtonStyleMode,
    ArcButtonPosition,
    ArcSwiper,
    ArcSwiperAttribute, // Required import. The ArcSwiper component's attributes rely on the ArcSwiperAttribute object. Do not remove this import.
    ArcSwiperController,
    // ...
  } from '@kit.ArkUI';
  // ...
  
  // To use it as the entry of a page, uncomment @Entry and delete the export keyword.
  // @Entry
  @Component
  export struct ArcSwiperToggle {
    private wearableSwiperController: ArcSwiperController = new ArcSwiperController();
  
    build() {
      // ...
        Column({ space: 12 }) {
          // ...
            Stack() {
              ArcSwiper(
                this.wearableSwiperController
              ) {
                // ...
              }
              .vertical(true)
              .indicator(false)
  
              // ...
  
  
              Column() {
                ArcButton({
                  options: new ArcButtonOptions({
                    label: 'previous',
                    position: ArcButtonPosition.TOP_EDGE,
                    styleMode: ArcButtonStyleMode.EMPHASIZED_LIGHT,
                    onClick: () => {
                      this.wearableSwiperController.showPrevious(); // Switch to the previous page using the controller.
                    }
                  })
                })
  
                Blank()
  
                ArcButton({
                  options: new ArcButtonOptions({
                    label: 'next',
                    position: ArcButtonPosition.BOTTOM_EDGE,
                    styleMode: ArcButtonStyleMode.EMPHASIZED_LIGHT,
                    onClick: () => {
                      this.wearableSwiperController.showNext(); // Switch to the next page using the controller.
                    }
                  })
                })
              }.width('100%').height('100%')
            }
            // ...
        }
        // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/cEiFNJXRQkCM-Ycrmeedkw/en-us_image_0000002828669015.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9D33C8447FAE07A431755949A3DAE3F86BF23583B2930159C6D4F498AE45829)
- Using the digital crown to switch between pages
  When the **ArcSwiper** component is focused, it can respond to digital crown rotations. Users can scroll through the **ArcSwiper** component by rotating the crown to browse content.
  ```
  ArcSwiper(
  // ···
  ) {
  // ···
  }
  // ···
  
  .focusable(true)
  .focusOnTouch(true)
  .defaultFocus(true)
  ```
  You can also adjust the sensitivity of the digital crown to events using the [digitalCrownSensitivity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper#digitalcrownsensitivity) attribute to adapt to different scales of data. For large datasets, you can increase the sensitivity; for smaller datasets, you can decrease it.
  ```
  ArcSwiper(
  // ···
  ) {
  // ···
  }
  // ···
  
  .digitalCrownSensitivity(CrownSensitivity.MEDIUM)
  ```

#### Setting the Swiping Direction

The **ArcSwiper** component supports both horizontal and vertical swiping, controlled primarily by the [vertical](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper#vertical) attribute.

When **vertical** is set to **true**, swiping occurs in the vertical direction. When **vertical** is set to **false**, swiping occurs in the horizontal direction. The default value is **false**.

- Example of using horizontal swiping:
  ```
  ArcSwiper() {
    // ···
  }
  .indicator(true)
  .vertical(false)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/SUSMOMDuQ4SRHmnpNNOr8g/en-us_image_0000002800109192.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E347C47CDD3164DBE265B060E6084634474EC73CFE80BA0DAFC1FAF6F02D193)
- Example of using vertical swiping with dots at the 3 o'clock direction:
  ```
  ArcSwiper() {
    // ···
  }
  .indicator(new ArcDotIndicator()
    .arcDirection(ArcDirection.THREE_CLOCK_DIRECTION))
  .vertical(true)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/lU2jUUTfSpiFVOgrENyFrw/en-us_image_0000002800269132.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8D9A3D8A5C8E214F7ACB01DB01960D873E98BD664099EFE094232563D0E2E0D)

#### Customizing the Transition Animation

Use the [customContentTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper#customcontenttransition) attribute to set a custom transition animation for **ArcSwiper**. Define the animation by adjusting opacity, scale, translation, and rendering layer for all pages within the viewport frame by frame in the callback.

```
import { Decimal } from '@kit.ArkTS';
import {
  ArcSwiper,
  ArcSwiperAttribute, // Required import. The ArcSwiper component's attributes rely on the ArcSwiperAttribute object. Do not remove this import.
} from '@kit.ArkUI';
// ...

// To use it as the entry of a page, uncomment @Entry and delete the export keyword.
// @Entry
@Component
export struct ArcSwiperAction {
  private MIN_SCALE: number = 0.1;
  @State backgroundColors: Color[] = [Color.Green, Color.Blue, Color.Yellow, Color.Pink, Color.Gray, Color.Orange];
  @State opacityList: number[] = [];
  @State scaleList: number[] = [];

  aboutToAppear(): void {
    for (let i = 0; i < this.backgroundColors.length; i++) {
      this.opacityList.push(1.0);
      this.scaleList.push(1.0);
    }
  }

  build() {
    // ...
      Column({ space: 12 }) {
        // ...
          ArcSwiper() {
            ForEach(this.backgroundColors, (backgroundColor: Color, index: number) => {
              Text(index.toString())
                .width(233)
                .height(233)
                .fontSize(50)
                .textAlign(TextAlign.Center)
                .backgroundColor(backgroundColor)
                .opacity(this.opacityList[index])
                .scale({ x: this.scaleList[index], y: this.scaleList[index] })
            })
          }
          .customContentTransition({
            timeout: 1000,
            transition: (proxy: SwiperContentTransitionProxy) => {
              if (proxy.position <= -1 || proxy.position >= 1) {
                // When a group of pages is completely scrolled out of the viewport, reset the attribute values.
                this.opacityList[proxy.index] = 1.0;
                this.scaleList[proxy.index] = 1.0;
              } else {
                let position: number = Decimal.abs(proxy.position).toNumber();
                this.opacityList[proxy.index] = 1 - position;
                this.scaleList[proxy.index] =
                  this.MIN_SCALE + (1 - this.MIN_SCALE) * (1 - position);
              }
            }
          })
          // ...
      }
      .width('100%')
      // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/JC5UySBaRlmDUK0abFgHhQ/en-us_image_0000002800109194.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=17E7C6AB5EBD42D8214F2C71372BE3D721671FFC0D51CA27DCCD4A75F9946F3E)

#### Implementing Swipe-to-Return

The swipe gesture of the **ArcSwiper** component may conflict with the swipe-to-return functionality. To resolve this, you can use [onGestureRecognizerJudgeBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#ongesturerecognizerjudgebegin) to determine whether **ArcSwiper** has scrolled to the beginning. This allows you to intercept the swipe gesture and enable the swipe-to-return functionality.

```
import {
  ArcSwiper,
  ArcSwiperAttribute, // Required import. The ArcSwiper component's attributes rely on the ArcSwiperAttribute object. Do not remove this import.
} from '@kit.ArkUI';
// ...

// To use it as the entry of a page, uncomment @Entry and delete the export keyword.
// @Entry
@Component
export struct ArcSwiperSideSlip {
  @State backgroundColors: Color[] = [Color.Green, Color.Blue, Color.Yellow, Color.Pink, Color.Gray, Color.Orange];
  innerSelectedIndex: number = 0;

  build() {
    // ...
      Column({ space: 12 }) {
        // ...
          ArcSwiper() {
            ForEach(this.backgroundColors, (backgroundColor: Color, index: number) => {
              Text(index.toString())
                .width(233)
                .height(233)
                .fontSize(50)
                .textAlign(TextAlign.Center)
                .backgroundColor(backgroundColor)
            })
          }
          .onAnimationStart((index: number, targetIndex: number) => {
            this.innerSelectedIndex = targetIndex;
          })
          .onGestureRecognizerJudgeBegin((event: BaseGestureEvent, current: GestureRecognizer,
            others: Array<GestureRecognizer>): GestureJudgeResult => { // When the implementation is about to succeed, set the recognizer enabling state based on the current component state.
            if (current) {
              let target = current.getEventTargetInfo();
              if (target && current.isBuiltIn() && current.getType() == GestureControl.GestureType.PAN_GESTURE) {
                let swiperTarget = target as ScrollableTargetInfo;
                if (swiperTarget instanceof ScrollableTargetInfo &&
                  (swiperTarget.isBegin() || this.innerSelectedIndex === 0)) { // Check whether the ArcSwiper has scrolled to the beginning: swiperTarget.isBegin() or innerSelectedIndex === 0.
                  let panEvent = event as PanGestureEvent;
                  if (panEvent && panEvent.offsetX > 0 && (swiperTarget.isBegin() || this.innerSelectedIndex === 0)) {
                    return GestureJudgeResult.REJECT;
                  }
                }
              }
            }
            return GestureJudgeResult.CONTINUE;
          })
          // ...
      }
      .width('100%')
      // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/X0zA5lQRRN6P0mi3jlXgSA/en-us_image_0000002828549091.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF23EC302BD4779F045C553450E5EDE2ED0DA529AE0347DD3F54F1E836F98B59)
