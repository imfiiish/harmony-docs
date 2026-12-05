---
title: "Common Gesture Event Conflicts"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-gesture-event-conflict-faq
fileName: arkts-gesture-event-conflict-faq
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Development FAQs"
updated: "2026-12-02 11:51:17"
---
# Common Gesture Event Conflicts

#### Scrolling Container Nesting

1. Swipe event conflict occurs when a **List** component is nested in a **Scroll** component.
  When a **List** component is nested in the **Scroll** component, the priority of the swipe gesture of the **List** is higher than that of the **Scroll**. Therefore, when the **List** component is scrolled, it does not respond to the scroll event of the **Scroll** component, and both components do not scroll together. To enable the **List** and **Scroll** components to scroll synchronously, you can use the [nestedScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#nestedscroll10) attribute to set the nested scrolling mode in the forward and backward directions to implement the scrolling association with the parent component.
  Use the **nestedScroll** attribute to set the nested scrolling mode of the **List** component. When [NestedScrollMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#nestedscrollmode10) is set to **SELF_FIRST**, the parent component continues to scroll after the **List** component scrolls to the edge of the page. When **NestedScrollMode** is set to **PARENT_FIRST**, the parent component scrolls first. After the parent component scrolls to the edge of the page, the **List** component is notified to continue scrolling. The sample code is as follows:
  ```
  @Entry
  @Component
  struct GesturesConflictScene1 {
    build() {
      Scroll() {
        Column() {
          Column()
            .height('30%')
            .width('100%')
            .backgroundColor(Color.Blue)
          List() {
            ForEach([1, 2, 3, 4, 5, 6], (item: string) => {
              ListItem() {
                Text(item.toString())
                  .height(300)
                  .fontSize(50)
                  .fontWeight(FontWeight.Bold)
              }
            }, (item: number) => item.toString())
          }
          .edgeEffect(EdgeEffect.None)
          .nestedScroll({
            scrollForward: NestedScrollMode.PARENT_FIRST,
            scrollBackward: NestedScrollMode.SELF_FIRST
          })
          .height('100%')
          .width('100%')
        }
      }
      .height('100%')
      .width('100%')
    }
  }
  ```
2. A swipe event conflict occurs when a **Web** component is nested in a **List** or **Scroller** component.
  When a **Web** component is nested in the **List** component and the web page loaded in the **Web** component also contains a scrollable view, scrolling the **Web** component up or down will not result in synchronous scrolling with the entire **List** component. This is because the swipe event of the **Web** component conflicts with the **List** component. If you want the **Web** component to scroll with the **List** component, add the [nestedScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#nestedscroll11) attribute to the **Web** component.
  ```
  Web(
    // ...
  )
    .nestedScroll({
      scrollForward: NestedScrollMode.PARENT_FIRST,
      scrollBackward: NestedScrollMode.SELF_FIRST
    })
  ```
  For details, see [Implementing Nested Scrolling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-nested-scrolling).

#### Binding Multiple Gestures of the Same Type When Using a Combined Gesture

When [TapGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-tapgesture) is set for both tap and double-tap gestures of a component, the double-tap gesture is invalid. This is because in the combined gestures that are in exclusive recognition mode, the gestures are recognized in the declared sequence. If one gesture is successfully recognized, the gesture recognition ends. In the following sample code, the tap gesture is placed in front of the double-tap gesture. Therefore, when a user double-taps, the tap gesture is recognized first and the double-tap gesture will not be recognized.

```
@Entry
@Component
struct GesturesConflictScene2 {
  @State count1: number = 0;
  @State count2: number = 0;

  build() {
    Column() {
      Text('Exclusive gesture\n' + 'Click count is:' + this.count1 + '\nDouble click count is:' + this.count2 + '\n')
        .fontSize(28)
    }
    .height(200)
    .width('100%')
    // The following gestures are mutually exclusive. After a gesture is successfully recognized, other gestures cannot be recognized by double-tapping.
    .gesture(
      GestureGroup(GestureMode.Exclusive,
        TapGesture({ count: 1 })
          .onAction(() => {
            this.count1++;
          }),
        TapGesture({ count: 2 })
          .onAction(() => {
            this.count2++;
          })
      )
    )
  }
}
```

You can set **GestureMode** to **Parallel** to enable parallel gesture recognition.

```
.gesture(
  GestureGroup(GestureMode.Parallel,
    TapGesture({ count: 2 })
      .onAction(() => {
        this.count2++;
      }),
    TapGesture({ count: 1 })
      .onAction(() => {
        this.count1++;
      })
  )
)
```

#### Conflict Between System Gestures and Custom Gestures

For gestures of the same type, system gestures take precedence over custom gestures. You can bind a custom gesture using [priorityGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#prioritygesture) or [parallelGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#parallelgesture). The following is an example.

For example, the response to the long press gesture on an image fails. After the long press gesture is added to the **Image** component, long pressing the image does not trigger the corresponding method but triggers a zoom-in animation. The sample code is as follows:

```
@Entry
@Component
struct GesturesConflictScene3 {
  @State message: string = 'Hello World';

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
        Image($r('app.media.startIcon'))
          .margin({ top: 100 })
          .width(360)
          .height(360)
          .gesture(
            LongPressGesture({ repeat: true })
              .onAction((event: GestureEvent) => {
              })
              // The touch and hold action ends.
              .onActionEnd(() => {
                try {
                  this.getUIContext().getPromptAction().showToast({ message: 'Long Press' });
                } catch (err) {
                  let error = err as BusinessError;
                  hilog.error(0x0000, 'testTag', `showToast err, code: ${error.code}, message: ${error.message}`);
                }
              })
          )
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

This is because the built-in long-press animation of the **Image** component conflicts with the user-defined long-press gesture [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture). You can use **priorityGesture** instead of [gesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#gesture) to bind gestures. In this way, only the user-defined **LongPressGesture** is responded to. If both of long-press gestures need to be executed, you can use **parallelGesture** to bind them.

```
.priorityGesture(
  LongPressGesture({ repeat: true })
    .onAction((event: GestureEvent) => {
    })
    .onActionEnd(() => {
      try {
        this.getUIContext().getPromptAction().showToast({ message: 'Long Press' });
      } catch (err) {
        let error = err as BusinessError;
        hilog.error(0x0000, 'testTag', `showToast err, code: ${error.code}, message: ${error.message}`);
      }
    })
  )
```

#### Gesture Event Transparent Transmission

Similar to touch events, gesture events can also be transparently transmitted through the [hitTestBehavior](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior#hittestbehavior) attribute. For example, in the following example, after the **hitTestBehavior** attribute of the upper-layer **Column** component is set to **HitTestMode.None**, the [SwipeGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-swipegesture) can be transparently transmit to the underlying **Column** component. The **HitTestMode.None** value indicates that the component does not receive events, but it does not block its sibling or child components from continuing hit testing.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct GesturesConflictScene4 {
  build() {
    Stack() {
      Column()
        .width('100%')
        .height('100%')
        .backgroundColor(Color.Black)
        .gesture(
          SwipeGesture({ direction: SwipeDirection.Horizontal }) // Horizontal swipe gesture
            .onAction((event) => {
              if (event) {
                try {
                  this.getUIContext().getPromptAction().showToast({ message: 'SwipeGesture' });
                } catch (err) {
                  let error = err as BusinessError;
                  hilog.error(0x0000, 'testTag', `showToast err, code: ${error.code}, message: ${error.message}`);
                }
              }
            })
        )
      Column()
        .width(300)
        .height(100)
        .backgroundColor(Color.Red)
        .hitTestBehavior(HitTestMode.None)
    }
    .width(300)
    .height(300)
  }
}
```

#### Gesture Conflict in Multi-Touch Scenarios

If multiple components on a page can respond to gesture events, several components may respond to gesture events at the same time when multiple fingers touch the screen, resulting in service exceptions. ArkUI provides the [monopolizeEvents](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-monopolize-events#monopolizeevents) attribute to address this issue. You can set it to **true** for the component that needs to respond to events independently.

In the following example, **.monopolizeEvents(true)** is set for **Button1**. When a finger touches Button1, gestures and events of other components are not triggered until the finger leaves.

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct GesturesConflictScene5 {
  @State message: string = 'Hello World';

  build() {
    Column() {
      Row({ space: 20 }) {
        Button('Button1')
          .width(100)
          .height(40)
          .monopolizeEvents(true)
        Button('Button2')
          .width(200)
          .height(50)
          .onClick(() => {
              try {
                this.getUIContext().getPromptAction().showToast({ message: 'GesturesConflictScene5 Button2 click' });
              } catch (err) {
                let error = err as BusinessError;
                hilog.error(0x0000, 'testTag', `showToast err, code: ${error.code}, message: ${error.message}`);
              }
          })
      }
      .margin(20)

      Text(this.message)
        .margin(15)
    }
    .width('100%')
    .gesture(
      TapGesture({ count: 1 })
        .onAction(() => {
          console.info('GesturesConflictScene5 TapGesture onAction.');
        }),
    )
  }
}
```

#### Dynamically Controlling the Custom Gesture Response

During gesture recognition, you can determine whether to respond to a gesture. For example, in the following sample code, the [onGestureJudgeBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-customize-judge#ongesturejudgebegin) callback is used to determine whether to respond to a gesture during gesture recognition. When the gesture is **GestureType.DRAG**, the gesture is ignored. As a result, the defined **onDragStart** event becomes invalid.

```
@Entry
@Component
struct GesturesConflictScene6 {
  @State message: string = 'Hello World';

  build() {
    Column()
      .width('100%')
      .height(200)
      .backgroundColor(Color.Brown)
      .onDragStart(() => {
        console.info('GesturesConflictScene6 Drag start.');
      })
      .gesture(
        TapGesture({ count: 1 })
          .tag('tap1')
          .onAction(() => {
            console.info('GesturesConflictScene6 TapGesture onAction.');
          }),
      )
      .onGestureJudgeBegin((gestureInfo: GestureInfo, event: BaseGestureEvent) => {
        if (gestureInfo.type === GestureControl.GestureType.LONG_PRESS_GESTURE) {
          let longPressEvent = event as LongPressGestureEvent;
          console.info('GesturesConflictScene6: ' + longPressEvent.repeat);
        }
        if (gestureInfo.type === GestureControl.GestureType.DRAG) {
          // If REJECT is returned, the drag gesture recognition fails.
          return GestureJudgeResult.REJECT;
        } else if (gestureInfo.tag === 'tap1' && event.pressure > 10) {
          return GestureJudgeResult.CONTINUE
        }
        return GestureJudgeResult.CONTINUE;
      })
  }
}
```

#### Managing Child Component Gestures by Parent Component

When gesture conflicts occur during nested scrolling between parent and child components, the parent component provides a mechanism to intervene in the child component's gesture response. The following example demonstrates how to use [enhanced gesture interception](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement) to dynamically control the scrolling of both inner and outer **Scroll** components within the [shouldBuiltInRecognizerParallelWith](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#shouldbuiltinrecognizerparallelwith) and [onGestureRecognizerJudgeBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#ongesturerecognizerjudgebegin) callbacks of the outer **Scroll** component.

1. First, collect the gestures that require parallel processing within the [shouldBuiltInRecognizerParallelWith](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#shouldbuiltinrecognizerparallelwith) method of the parent **Scroll** component. In the sample code, the gesture recognizer **childRecognizer** of the child component is collected, enabling it to process in parallel with the parent component's gesture recognizer (**currentRecognizer**).
2. Call the **onGestureRecognizerJudgeBegin()** method to determine whether the scrollable component has reached the top or bottom for service logic processing. By dynamically controlling the enablement of the gesture recognizers, you can determine whether **childRecognizer** and **currentRecognizer** of the parallel processor are active.
  ```
  @Entry
  @Component
  struct GesturesConflictScene7 {
    scroller: Scroller = new Scroller();
    scroller2: Scroller = new Scroller();
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
    private childRecognizer: GestureRecognizer = new GestureRecognizer();
    private currentRecognizer: GestureRecognizer = new GestureRecognizer();
  
    build() {
      Stack({ alignContent: Alignment.TopStart }) {
        Scroll(this.scroller) {
          Column() {
            Text('Scroll Area')
              .width('100%')
              .height(150)
              .backgroundColor(0xFFFFFF)
              .borderRadius(15)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .margin({ top: 10 })
            Scroll(this.scroller2) {
              Column() {
                Text('Scroll Area2')
                  .width('100%')
                  .height(150)
                  .backgroundColor(0xFFFFFF)
                  .borderRadius(15)
                  .fontSize(16)
                  .textAlign(TextAlign.Center)
                  .margin({ top: 10 })
                Column() {
                  ForEach(this.arr, (item: number) => {
                    Text(item.toString())
                      .width('100%')
                      .height(200)
                      .backgroundColor(0xFFFFFF)
                      .borderRadius(15)
                      .fontSize(20)
                      .textAlign(TextAlign.Center)
                      .margin({ top: 10 })
                  }, (item: string) => item)
                }
                .width('100%')
              }
            }
            .id('innerScroll')
            .scrollBar(BarState.Off)
            .width('100%')
            .height(800)
          }.width('100%')
        }
        .id('outerScroll')
        .height(600)
        .scrollBar(BarState.Off)
        .shouldBuiltInRecognizerParallelWith((current: GestureRecognizer, others: Array<GestureRecognizer>) => {
          for (let i = 0; i < others.length; i++) {
            let target = others[i].getEventTargetInfo();
            if (target) {
              if (target.getId() === 'innerScroll' && others[i].isBuiltIn() &&
                others[i].getType() === GestureControl.GestureType.PAN_GESTURE) {
                this.currentRecognizer = current;
                this.childRecognizer = others[i];
                return others[i];
              }
            }
          }
          return undefined;
        })
        .onGestureRecognizerJudgeBegin((event: BaseGestureEvent, current: GestureRecognizer,
          others: Array<GestureRecognizer>) => {
          if (current) {
            let target = current.getEventTargetInfo();
            if (target) {
              if (target.getId() === 'outerScroll' && current.isBuiltIn() &&
                current.getType() === GestureControl.GestureType.PAN_GESTURE) {
                if (others) {
                  for (let i = 0; i < others.length; i++) {
                    let target = others[i].getEventTargetInfo() as ScrollableTargetInfo;
                      if (target instanceof ScrollableTargetInfo && target.getId() == 'innerScroll') {
                      let panEvent = event as PanGestureEvent;
                      if (target.isEnd()) {
                        if (panEvent && panEvent.offsetY < 0) {
                          this.childRecognizer.setEnabled(false)
                          this.currentRecognizer.setEnabled(true)
                        } else {
                          this.childRecognizer.setEnabled(true)
                          this.currentRecognizer.setEnabled(false)
                        }
                      } else if (target.isBegin()) {
                        if (panEvent.offsetY > 0) {
                          this.childRecognizer.setEnabled(false)
                          this.currentRecognizer.setEnabled(true)
                        } else {
                          this.childRecognizer.setEnabled(true)
                          this.currentRecognizer.setEnabled(false)
                        }
                      } else {
                        this.childRecognizer.setEnabled(true)
                        this.currentRecognizer.setEnabled(false)
                      }
                    }
                  }
                }
              }
            }
          }
          return GestureJudgeResult.CONTINUE;
        })
      }
      .width('100%')
      .height('100%')
      .backgroundColor(0xF1F3F5)
      .padding(12)
    }
  }
  ```
