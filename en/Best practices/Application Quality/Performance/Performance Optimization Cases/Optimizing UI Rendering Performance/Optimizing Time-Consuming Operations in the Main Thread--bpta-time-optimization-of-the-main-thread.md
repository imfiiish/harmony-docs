---
title: "Optimizing Time-Consuming Operations in the Main Thread"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-time-optimization-of-the-main-thread
fileName: bpta-time-optimization-of-the-main-thread
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing UI Rendering Performance"
updated: "2026-11-23 13:53:05"
---
# Optimizing Time-Consuming Operations in the Main Thread

#### Overview

In app development practices, it is important to effectively prevent the main thread from performing redundant and time-consuming operations. This can effectively reduce the load of the main thread and speed up the UI response. In scenarios where high-frequency callbacks are frequently triggered in a short period of time, time-consuming operations in the APIs need to be avoided to ensure that the main thread is not occupied for a long time. This prevents UI rendering from being blocked to avoid frame freezing. This topic describes common redundant operations, common high-frequency callback scenarios, and other main thread optimization methods during development.

#### Common Redundant Operations

In software development, redundant operations refer to operations that are unnecessary, repeatedly performed, and do not substantially contribute to program functions. These operations waste compute resources and reduce the running efficiency of the program, especially in a high-frequency call scenario. The following lists some common redundant operations in the release version:

- Printing debug logs
- Tracing
- Calling redundant or empty items
  You are advised to use the [Code Linter scanning tool](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter) for code inspection, focusing specifically on the [@performance/hp-arkui-avoid-empty-callback](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-avoid-empty-callback) rule. If issues related to this rule are identified in the scan results, adjust your code by following the optimization suggestions provided in this section.

Negative example: Printing redundant logs, tracing, and calling items without service code in the release version

```
import { hilog, hiTraceMeter } from '@kit.PerformanceAnalysisKit';

// Redundant operations are counterexamples
@Entry
@Component
struct RedundantOperation {
  private arr: number[] = [];

  aboutToAppear(): void {
    for (let i = 0; i < 500; i++) {
      this.arr[i] = i;
    }
  }

  build() {
    Column() {
      Row({ space: 5 }) {
        Column() {
          Image($r('app.media.chevron_left'))
            .width(16)
            .height(16)
        }
        .width(40)
        .height(40)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#E8E8E8')
        .borderRadius(40)
        .onClick(() => {
          this.getUIContext().getRouter().back({
            url: 'pages/Index'
          });
        })

        Text('Redundant operations')
          .fontSize(20)
          .fontWeight(700)
          .height(26)
      }
      .width('100%')
      .height(56)
      .margin({ top: 36 })

      Scroll() {
        List() {
          ForEach(this.arr, (item: number) => {
            ListItem() {
              Text('TextItem' + item)
                .width('100%')
                .padding({ left: 12 })
            }
            .onAreaChange(() => {
              // No business operations
              // Negative example.
            })
            .width('100%')
            .height(48)
          }, (item: number) => item.toString())
        }
        .divider({ strokeWidth: 1, color: '#F5F5F5' })
        .width('100%')
        .height('100%')
      }
      .width('100%')
      .height('86%')
      .margin({ top: 8 })
      .backgroundColor(Color.White)
      .borderRadius(20)
      .onWillScroll(() => {
        hiTraceMeter.startTrace('ScrollSlide', 1001);

        hilog.debug(0x0000, 'Sample', 'Debug %{public}s', 'contents: logs');
        // Business logic
        // ...
        hiTraceMeter.finishTrace('ScrollSlide', 1001);
      })
    }
    .backgroundColor('#F5F5F5')
    .height('100%')
    .padding({ left: 16, right: 16, bottom: 16 })
  }
}
```

Positive example: Deleting redundant debug logs, tracing items, and empty calls without service code from the release version

```
// Redundancy operation example
@Entry
@Component
struct NoRedundantOperation {
  private arr: number[] = [];

  aboutToAppear(): void {
    for (let i = 0; i < 500; i++) {
      this.arr[i] = i;
    }
  }

  build() {
    Column() {
      Row({ space: 5 }) {
        Column() {
          Image($r('app.media.chevron_left'))
            .width(16)
            .height(16)
        }
        .width(40)
        .height(40)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#E8E8E8')
        .borderRadius(40)
        .onClick(() => {
          this.getUIContext().getRouter().back({
            url: 'pages/Index'
          });
        })

        Text('No redundant operations')
          .fontSize(20)
          .fontWeight(700)
          .height(26)
      }
      .width('100%')
      .height(56)
      .margin({ top: 36 })

      Scroll() {
        List() {
          ForEach(this.arr, (item: number) => {
            ListItem() {
              Text('TextItem' + item)
                .width('100%')
                .padding({ left: 12 })
            }
            .width('100%')
            .height(48)
          }, (item: number) => item.toString())
        }
        .divider({ strokeWidth: 1, color: '#F5F5F5' })
        .width('100%')
        .height('100%')
      }
      .margin({ top: 8 })
      .width('100%')
      .height('86%')
      .backgroundColor(Color.White)
      .borderRadius(20)
      .onWillScroll(() => {
        // Business logic
        // ...
  }
}
```

**Figure 1**Negative example of the "H:ScrollSlide" trace label 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/lh6A1_MSQ8yGSsNucFqFyA/en-us_image_0000002823965427.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=096DD9BFD307A0FE95EEECF0289780377822BFC62AB9426ED9C42893EDBA4B9F)

As shown in the preceding figure, 424 log printing and trace operations are triggered during the swiping process of 3.5s. The average time for printing a log is 84 μs. Therefore, the redundant debug logs waste 35.616 ms. You are advised to delete the printing of invalid logs in the release version.

For redundant callbacks that do not contain any service logic code in the callback function body, even if you do not perform any substantial operations in the callback functions, the underlying layer of the system still consumes resources to monitor the occurrence of corresponding events as long as the callback API (such as **onAreaChange**) is registered. For example, it calculates the position or size change of a component and transfers the data to ArkTS. Even if the data is not effectively used at the ArkTS layer, the underlying computing and communication overhead already exists. Therefore, to avoid unnecessary resource consumption and improve app performance, you need to carefully review and remove such callback function registrations that are not actually used. During development, you need to avoid redundant operations and time-consuming operations in high-frequency callback scenarios. The following describes the high-frequency callback scenarios and time-consuming operations that need to be avoided.

#### High-Frequency Callback Scenarios

High-frequency callback APIs refer to events or callback functions that are frequently triggered during app running. Time-consuming operations need to be avoided in the following common high-frequency callback scenarios:

- High-Frequency Event Callback
- Component Reuse Callback
- Component Lifecycle Callback
- Repeated Rendering
- Component Properties

#### High-Frequency Event Callback

For example, system events such as touch events, drag events, movement events, component area change events, and swipe events are frequently triggered during the running of an app. If time-consuming operations are performed in these callback APIs, frame freezing and frame loss may occur in the app. The following analyzes the performance differences in the scenario where the **onWillScroll** function is frequently called when the **Scroll** component is swiping.

**Scenario Case**

Case 1: Time-consuming operations are performed in the **onWillScroll** callback.

```
// onWillScroll high-frequency event callback counterexample
@Entry
@Component
struct NegativeOfOnScroll {
  private arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

  count(): number {
    let temp: number = 0;
    for (let i = 0; i < 1000000; i++) {
      temp += 1;
    }
    return temp;
  }

  build() {
    Column() {
      Row({ space: 5 }) {
        Column() {
          Image($r('app.media.chevron_left'))
            .width(16)
            .height(16)
        }
        .width(40)
        .height(40)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#E8E8E8')
        .borderRadius(40)
        .onClick(() => {
          this.getUIContext().getRouter().back({
            url: 'pages/Index'
          });
        })

        Text($r('app.string.negative_of_onScroll'))
          .fontSize(20)
          .fontWeight(700)
          .height(26)
      }
      .width('100%')
      .height(56)
      .margin({ top: 20 })

      Scroll() {
        List() {
          ForEach(this.arr, (item: number) => {
            ListItem() {
              Text('TextItem' + item)
                .width('100%')
                .padding({ left: 12 })
            }
            .width('100%')
            .height(48)
          }, (item: number) => item.toString())
        }
        .divider({ strokeWidth: 1, color: '#F5F5F5' })
        .width('100%')
        .height('100%')
      }
      .width('100%')
      .height(492)
      .margin({ top: 8 })
      .backgroundColor(Color.White)
      .borderRadius(20)
      .onWillScroll(() => {
        hiTraceMeter.startTrace('ScrollSlide', 1001);
        hilog.info(0x0000, 'Sample', '%{public}s', 'Scroll TextItem');
        // Time-consuming operation
        this.count();
        // Business logic
        // ...
        hiTraceMeter.finishTrace('ScrollSlide', 1001);
      })
    }
    .padding(16)
    .height('100%')
    .backgroundColor('#F5F5F5')
  }
}
```

Case 2: Time-consuming operations are not performed in the **onWillScroll** callback.

```
// onWillScroll high-frequency event callback positive example
@Entry
@Component
struct PositiveOfOnScroll {
  private arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

  build() {
    Column() {
      Row({ space: 5 }) {
        Column() {
          Image($r('app.media.chevron_left'))
            .width(16)
            .height(16)
        }
        .width(40)
        .height(40)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#E8E8E8')
        .borderRadius(40)
        .onClick(() => {
          this.getUIContext().getRouter().back({
            url: 'pages/Index'
          });
        })

        Text($r('app.string.positive_of_onScroll'))
          .fontSize(20)
          .fontWeight(700)
          .height(26)
      }
      .width('100%')
      .height(56)
      .margin({ top: 20 })

      Scroll() {
        List() {
          ForEach(this.arr, (item: number) => {
            ListItem() {
              Text('TextItem' + item)
                .width('100%')
                .padding({ left: 12 })
            }
            .width('100%')
            .height(48)
          }, (item: number) => item.toString())
        }
        .divider({ strokeWidth: 1, color: '#F5F5F5' })
        .width('100%')
        .height('100%')
      }
      .width('100%')
      .height(492)
      .margin({ top: 8 })
      .backgroundColor(Color.White)
      .borderRadius(20)
      .onWillScroll(() => {
        hiTraceMeter.startTrace('ScrollSlide', 1001);
        hilog.info(0x0000, 'Sample', '%{public}s', 'Scroll TextItem');
        // Business logic
        // ...
        hiTraceMeter.finishTrace('ScrollSlide', 1001);
      })
    }
    .padding(16)
    .height('100%')
    .backgroundColor('#F5F5F5')
  }
}
```

**Result Comparison**

The following describes how to customize trace data to collect statistics on the time consumption difference and frame rate difference of a single onWillScroll event callback in different scenarios.

- Time consumption comparison

**Figure 2**Case 1: Duration for the onWillScroll event callback 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/uTqax-23TRaCkboQGm-QwA/en-us_image_0000002795405438.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EC72759A2C02AA616E5C161A97F2ECFA39A56EC785A78203E5DD038840FFEC9)

**Figure 3**Case 2: Duration for the onWillScroll event callback 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/o1pTsE0sT4uzsiRbus-m-Q/en-us_image_0000002823965423.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=89B6E0FE9E5EC8048434724B75A3EC7083995035D92154B09D32AF9F1BE2C124)

- Frame rate comparison

**Figure 4**Frame loss rate of time-consuming operations in onWillScroll 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/FAsE1fMYQR2LZkX-wAfY0g/en-us_image_0000002823965425.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAD011271372EFC132336C4F9DBED99AB2B49F6C6D9D10075E64C0BFBDB899EE)

**Figure 5**Frame loss rate of time-consuming operations not performed in onWillScroll 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/doOiV5XvT5yemhnLKZZOfg/en-us_image_0000002795565364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B7B7C5A50A514009E9825E63EBD9E585C5656FFCA34CBEBF5903CFCBA550D38)

**Figure 6**Trace details of the first frame 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/-kHx_cuQREuHGHCUyePqXw/en-us_image_0000002795405440.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=B34B704C8088FA5080D1809DC7B1DD6F4555C8E1EE0895AA969F28F87D0C903D)

As shown in Figure 2 and Figure 3, the **onWillScroll** event callback involves time-consuming operations, which take about 20 ms of the main thread. It can be learned from Figure 4 that, in the swiping process with a time-consuming operation, a frame loss rate is up to 87.5%. According to the trace details of the first frozen frame in Figure 6, the expected duration is 8.3 ms. Due to the impact of time-consuming operations in **onWillScroll**, the actual duration is 25 ms, which is far longer than the expected duration. If the callback function is triggered continuously in a short period of time, continuous frame loss occurs. Therefore, during development, you should avoid time-consuming operations in high-frequency event callback. Otherwise, app performance will deteriorate seriously.

In this example, performance tracing is enabled at the beginning of the **onWillScroll** event callback and disabled before the event callback ends to test the performance difference of time-consuming operations. For details about performance tracing, see [@ohos.hiTraceMeter (Performance Tracing)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hitracemeter). For details about frame rate detection and frame loss analysis in this example, see [Frame Rate Analysis](https://developer.huawei.com/consumer/en/doc/best-practices/bpta-zhenlv).

The frame rate statistics and analysis procedures in different scenarios are similar. Therefore, the following sections do not describe the frame rate statistics and analysis in different scenarios.

#### Component Reuse Callback

In the swiping scenario, to reuse a component, you need to use the lifecycle callback **aboutToReuse** function to update the state variable of the component. During swiping, **aboutToReuse** is frequently called. So time-consuming operations in **aboutToReuse** will cause frame freezing and frame loss. The following case is subject to the scenario where the Grid lazy loading component is reused.

**Scenario Case**

Negative example: Perform time-consuming operations in aboutToReuse.

```
// ...
// Simulate time-consuming operations with loop functions
count(): number {
  let temp: number = 0;
  for (let index = 0; index < 1000000; index++) {
    temp += 1;
  }
  return temp;
}

aboutToReuse(params: Record<string, number>): void {
  hiTraceMeter.startTrace('ReuseOfGrid', 1001);
  this.item = params.item;
  // Simulate time-consuming operations
  this.count();
  hiTraceMeter.finishTrace('ReuseOfGrid', 1001);
}

// ...
```

Positive example: Do not perform time-consuming operations in aboutToReuse.

```
// ...
aboutToReuse(params: Record<string, number>): void {
  hiTraceMeter.startTrace('ReuseOfGrid', 1001);
  this.item = params.item;
  hiTraceMeter.finishTrace('ReuseOfGrid', 1001)
}

// ...
```

**Result Comparison**

**Figure 7**Duration for a single aboutToReuse event during swiping in the negative example 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/w1vkgqvtRD6bKPLTzRfV6Q/en-us_image_0000002795405436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=23A93CEF623D24A1C21B31F23BECC3B028407AFDB6B8F66110E6E3D1231890EC)

**Figure 8**Duration for a single aboutToReuse event during swiping in the positive example 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/V5pggtOXTAC7-qy2JXUYKg/en-us_image_0000002795405432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAB8202AED9AE146C089BCE43106D1213DCCB3574F2EA6040EA28E153B4189E8)

As shown in Figure 7, the **H:ReuseOfGrid** label in the trace of the negative example shows that the execution of a single **aboutToReuse** event takes 20 ms. According to the **H:ReuseOfGrid** label in the trace shown in Figure 8, the execution of a single **aboutToReuse** event takes only 56 μs. The execution of a single **aboutToReuse** event with time-consuming operations takes much longer time than the expected duration (8.3 ms). If **aboutToReuse** is frequently called by Grid swiping, frame loss and frame freezing occur continuously, and the performance deteriorates seriously. Therefore, you need to avoid time-consuming operations in **aboutToReuse** when reusing components.

#### Component Lifecycle Callback

If components need to be frequently created and destroyed, the component lifecycle callback functions **aboutToAppear** and **aboutToDisappear** are frequently called. The following shows how to use conditional rendering to simulate frequent creation and destruction of components by tapping the button to switch between custom components A and B.

Add time-consuming operations to the lifecycle callback functions **aboutToAppear** and **aboutToDisappear** of custom components A and B.

```
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct MyComponent {
  // Toggles the custom component flag
  @State flag: boolean = false;

  build() {
    Column({ space: 10 }) {
      Row({ space: 5 }) {
        Column() {
          // $r('app.media.chevron_left') It needs to be replaced with the resources required by the developers
          Image($r('app.media.chevron_left'))
            .width(16)
            .height(16)
        }
        .width(40)
        .height(40)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#E8E8E8')
        .borderRadius(40)
        .onClick(() => {
          this.getUIContext().getRouter().back({
            url: 'pages/Index'
          });
        })

        Text('Conditional rendering')
          .fontSize(20)
          .fontWeight(700)
          .height(26)
      }
      .width('100%')
      .height(56)
      .margin({ top: 36 })

      // Use conditional rendering to simulate a scene where components are frequently created and destroyed with the click of a button
      if (this.flag) {
        // Custom component A
        CustomComponentA()
      } else {
        // Custom component B
        CustomComponentB()
      }
      Button('switch custom component')
        .width('100%')
        .backgroundColor('#0A59F7')
        .onClick(() => {
          // Click the button to switch to the custom component
          this.flag = !this.flag;
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.SpaceBetween)
    .padding({ left: 16, right: 16, bottom: 44 })
    .backgroundColor('#F5F5F5')
  }
}

@Component
struct CustomComponentA {
  aboutToAppear(): void {
    let temp: number = 0;
    for (let i = 0; i < 1000000; i++) {
      temp += 1;
    }
    hilog.info(0x0001, 'Sample', `%{public}s', 'CustomComponentA aboutToAppear ${temp}`);
  }

  aboutToDisappear(): void {
    let temp: number = 0;
    for (let i = 0; i < 1000000; i++) {
      temp += 1;
    }
    hilog.info(0x0001, 'Sample', '%{public}s', `CustomComponentA aboutToDisappear ${temp}`);
  }

  build() {
    Column()
      .backgroundColor(Color.Blue)
      .width(200)
      .height(200)
  }
}

@Component
struct CustomComponentB {
  aboutToAppear(): void {
    let temp: number = 0;
    for (let i = 0; i < 1000000; i++) {
      temp += 1;
    }
    hilog.info(0x0001, 'Sample', '%{public}s', `CustomComponentB aboutToAppear ${temp}`);
  }

  aboutToDisappear(): void {
    let temp: number = 0;
    for (let i = 0; i < 1000000; i++) {
      temp += 1;
    }
    hilog.info(0x0001, 'Sample', '%{public}s', `CustomComponentB aboutToDisappear ${temp}`);
  }

  build() {
    Column()
      .backgroundColor(Color.Gray)
      .width(200)
      .height(200)
  }
}
```

As the conditional rendering is used in the example, the **aboutToDisappear** function is called each time the previous custom component is destroyed and the **aboutToAppear** function is called each time a component is created. Therefore, if components are frequently created and destroyed, you need to avoid time-consuming operations if possible.

#### Repeated Rendering

In the swiping scenario for lazy loading, the framework is used to create components in line with the viewpoint of the scrolling container. The lazy loading API is described as follows:

```
LazyForEach(
    dataSource: IDataSource,  // Data sources requiring iterative data processing
    itemGenerator: (item: Object, index: number) => void,  // Subcomponent build function
    keyGenerator?: (item: Object, index: number) => string // Key-value generation function
): void
```

Therefore, during swiping, the framework frequently calls the child component generation function (itemGenerator), key value generation function (keyGenerator), and the getData function of the dataSource function for obtaining index data. If time-consuming operations are performed in **itemGenerator**, **keyGenerator**, and **getData** (for example, time-consuming functions are transferred as input parameters), frame freezing and frame loss may occur.

The positive and negative examples of the three functions are similar. Therefore, the test is performed only on **itemGenerator**. The following analysis is subject to the component reuse scenario upon the Grid lazy loading.

For details about the **itemGenerator** and **keyGenerator** functions, see [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach). For details about the **getData** function, see [IDataSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach#idatasource).

In this example, the child component generation function for lazy loading is the generation function of the **GridItem** component.

Negative example: Execute the

itemGeneratorFunc()

time-consuming function in

itemGenerator

.

```
// ...
aboutToAppear(): void {
  // ...
}

// Simulate time-consuming operations
itemGeneratorFunc(item: number): number {
  let temp: number = 0;
  for (let index = 0; index < 1000000; index++) {
    temp += 1;
  }
  item += temp;
  return item;
}

build() {
  Column() {
    Row({ space: 5 }) {
      Column() {
        Image($r('app.media.chevron_left'))
          .width(16)
          .height(16)
      }
      .width(40)
      .height(40)
      .justifyContent(FlexAlign.Center)
      .backgroundColor('#E8E8E8')
      .borderRadius(40)
      .onClick(() => {
        this.getUIContext().getRouter().back({
          url: 'pages/Index'
        });
      })

      Text('Loop rendering counterexamples')
        .fontSize(20)
        .fontWeight(700)
        .height(26)
    }
    .padding({ left: 16, right: 16 })
    .width('100%')
    .height(56)
    .margin({ top: 36 })

    Column({ space: 5 }) {
      Grid() {
        LazyForEach(this.data, (item: number) => {
          GridItem() {
            // Use reusable custom components
            ReusableChildComponent({ item: item })
          }
        }, (item: number) => item.toString())
      }
      // ...
    }
    .margin({ top: 12 })
  }
  .backgroundColor('#F5F5F5')
}
```

Positive example: Do not perform time-consuming operations in **itemGenerator**.

**Result Comparison**

**Figure 9**Sliding effect of time-consuming operations in itemGenerator 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/_g8cQArQSqWQSxojRcs15g/en-us_image_0000002824005405.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=33830A58420BE02C2CFC620433694DDCA858997A11E8DD09E794321B534009AA)

**Figure 10**Sliding effect of normal operations in itemGenerator 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/hUhZgU11T7C-QqzN9fH31g/en-us_image_0000002824005409.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=64F349FB89CB26EBA7E1DB4441BA5E6CB8B3CDF39CC7152D025DD2F754ADC9D3)

Figure 9 shows a swiping effect of time-consuming operations in the **itemGenerator** input parameter function. It is clear that there are problems such as frame freezing and slow item node update during swiping. Figure 10 shows the time-consuming operation in **aboutToAppear**, and the swiping effect of transferring the value of **timeConsumingValue** calculated by the time-consuming operation to **itemGenerator**. As shown in the figure, the swiping is smooth and no frame freezing problem occurs.

Therefore, in the lazy loading swiping scenario, avoid time-consuming operations in **itemGenerator**, **keyGenerator**, and **getData** of LazyForEach. This can effectively reduce frame freezing and frame loss and improve user experience.

#### Component Properties

When an attribute of a component is refreshed, other attributes of the component are refreshed accordingly. In scenarios where component attributes need to be frequently updated, if other attributes that do not need to be updated in the component call time-consuming functions as input parameters, unnecessary performance deterioration, frame freezing, or frame loss may occur.

The following are examples of changing the width of the **Row** component by tapping a button.

Negative example: Use the time-consuming function as the input parameter for the height of the **Row** component.

```
@Entry
@Component
struct NegativeOfProperty {
  // Row Width
  @State rowWidth: number = 200;

  getHeight(): number {
    let height: number = 0;
    // Simulate time-consuming operations with loop functions
    for (let index = 0; index < 1000000; index++) {
      height += 0.0001;
    }
    return height;
  }

  build() {
    Column() {
      Row({ space: 5 }) {
        Column() {
          Image($r('app.media.chevron_left'))
            .width(16)
            .height(16)
        }
        .width(40)
        .height(40)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#E8E8E8')
        .borderRadius(40)
        .onClick(() => {
          this.getUIContext().getRouter().back({
            url: 'pages/Index'
          });
        })

        Text('Component property counterexamples')
          .fontSize(20)
          .fontWeight(700)
          .height(26)
      }
      .width('100%')
      .height(56)
      .margin({ top: 36 })

      Row()
        .width(this.rowWidth)
        .height(this.getHeight())
        .backgroundColor(Color.Blue)

      Button('change row width')
        .onClick(() => {
          this.rowWidth = this.rowWidth + 20;
          if (this.rowWidth > 300) {
            this.rowWidth = 200;
          }
        })
        .width('100%')
        .backgroundColor('#0A59F7')
    }
    .justifyContent(FlexAlign.SpaceBetween)
    .width('100%')
    .height('100%')
    .padding({ left: 16, right: 16, bottom: 44 })
    .backgroundColor('#F5F5F5')
  }
}
```

Positive example: Height rowHeight of the result returned to the Row component after the TaskPool is used to process time-consuming operations.

```
import { taskpool } from '@kit.ArkTS'; // Task pools
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Concurrent
function getHeight(): number {
  let height: number = 0;
  // Simulate time-consuming operations with loop functions
  for (let index = 0; index < 1000000; index++) {
    height += 0.0001;
  }
  hilog.info(0x0000, 'Sample', '%{public}s', 'Scenario 4 call getHeight');
  return height;
}

// Execute getHeight
taskpool.execute(getHeight).then((value: Object) => {
  AppStorage.setOrCreate('height', value);
}).catch((error: BusinessError)=>{
  hilog.error(0x0000,'',`execute failed. code=${error.code}, message=${error.message}`);
});

@Entry
@Component
struct PositiveOfProperty {
  // Row width
  @State rowWidth: number = 200;
  // Row height
  @StorageLink('height') rowHeight: number = 0;
  // The number of times you click the button to change the width of the row
  private count: number = 0;

  build() {
    Column({ space: 10 }) {
      Row({ space: 5 }) {
        Column() {
          Image($r('app.media.chevron_left'))
            .width(16)
            .height(16)
        }
        .width(40)
        .height(40)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#E8E8E8')
        .borderRadius(40)
        .onClick(() => {
          this.getUIContext().getRouter().back({
            url: 'pages/Index'
          });
        })

        Text('Component property examples')
          .fontSize(20)
          .fontWeight(700)
          .height(26)
      }
      .width('100%')
      .height(56)
      .margin({ top: 36 })

      Row()
        .width(this.rowWidth)
        .height(this.rowHeight)
        .backgroundColor(Color.Blue)

      Button('change row width')
        .width('100%')
        .backgroundColor('#0A59F7')
        .onClick(() => {
          this.rowWidth = this.rowWidth + 20;
          this.count++;
          hilog.info(0x0000, 'Sample', 'Scenario 4 call getHeight: %{public}s', this.count);
          if (this.rowWidth > 300) {
            this.rowWidth = 200;
          }
        })
    }
    .justifyContent(FlexAlign.SpaceBetween)
    .width('100%')
    .height('100%')
    .padding({ left: 16, right: 16, bottom: 44 })
    .backgroundColor('#F5F5F5')
  }
}
```

When an attribute of a component is refreshed, other attributes of the component are refreshed accordingly. Each time you tap the button to change the width of the Row component, the height of the Row component is updated accordingly. In the negative example, the time-consuming input parameter function **getHeight()** of the **Row** height is called each time the width **rowWidth** of the **Row** component is changed. In the positive example, the time-consuming function **getHeight()** is executed only once in taskpool mode during page loading. Then, the returned result is directly assigned to the **Row** height variable **rowHeight**. Each time the width **rowWidth** of the **Row** component is changed, the time-consuming function **getHeight()** does not need to be repeatedly called, which effectively reduces unnecessary performance overheads.

Therefore, when a component attribute is frequently updated, time-consuming operations (for example, using a time-consuming function input parameter for the attribute) should be avoided. This can effectively reduce frame freezing and frame loss of an app, and improve user experience.

#### Other Optimization Methods for Main Threads

When a main thread encounters time-consuming operations, you can optimize the performance from the following aspects:

- Avoid Using Time-consuming APIs
- Use Multi-thread Capability
- @Sendable Decorator

#### Avoiding Using Time-consuming APIs

During app development, APIs provided by the system are often called for missions such as reading local files and processing server data. Improper use of APIs may cause performance problems such as delay, frame freezing, and frame loss. This topic uses the following APIs provided by the system as an example to describe the precautions in use. The following uses the **ResourceManager** API for obtaining resources synchronously as an example.

You are advised to use the [Code Linter scanning tool](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter) for code inspection, focusing specifically on the [@performance/hp-arkui-use-taskpool-for-web-request](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hp-arkui-use-taskpool-for-web-request) rule. If issues related to this rule are identified in the scan results, adjust your code by following the optimization suggestions provided in this section.

**ResourceManager**

ResourceManager can obtain resources through the **getXXXSync** interface in either of the following ways: 1. Obtain **resourceManager.getStringSync($r('app.string.test'))** through the resource object. 2. Obtains **resourceManager.getStringSync($r('app.string.test').id)** by ID. The following uses [getStringSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getstringsync9) as an example to test whether the two types of parameters differ in time consumption during usage.

- Obtaining the value through the resource object (discarded and not recommended)
  ```
  import { hilog, hiTraceMeter } from '@kit.PerformanceAnalysisKit';
  
  
  @Entry
  @Component
  struct GetStrOfResource {
    @State message: string = 'getStringSync';
  
    aboutToAppear(): void {
      hiTraceMeter.startTrace('getStringSync', 1);
      // The input parameter of the getStringSync operation directly uses the resource and does not use the resource ID
      try {
        this.getUIContext().getHostContext()!.resourceManager.getStringSync($r('app.string.test'))
      } catch (error) {
        hilog.error(0x0000,'',`getStringSync failed. code=${error.code}, message=${error.message}`);
      }
      hiTraceMeter.finishTrace('getStringSync', 1)
    }
  
    build() {
      Column() {
        Row({ space: 5 }) {
          Column() {
            Image($r('app.media.chevron_left'))
              .width(16)
              .height(16)
          }
          .width(40)
          .height(40)
          .justifyContent(FlexAlign.Center)
          .backgroundColor('#E8E8E8')
          .borderRadius(40)
          .onClick(() => {
            this.getUIContext().getRouter().back({
              url: 'pages/Index'
            });
          })
  
          Text('Through resource objects')
            .fontSize(20)
            .fontWeight(700)
            .height(26)
        }
        .width('100%')
        .height(56)
        .margin({ top: 20 })
  
        TextArea({text: this.message})
          .height('40%')
      }
      .height('100%')
      .width('100%')
      .padding(16)
      .backgroundColor('#F5F5F5')
    }
  }
  ```

- Obtaining resources by ID
  ```
  import { hilog, hiTraceMeter } from '@kit.PerformanceAnalysisKit';
  
  @Entry
  @Component
  struct GetStrOfId {
    @State message: string = 'getStringSyncAfter';
  
    aboutToAppear(): void {
      hiTraceMeter.startTrace('getStringSyncAfter', 1);
      // The input parameter of the getStringSync operation directly uses the resource and resource ID
      try {
        this.getUIContext().getHostContext()!.resourceManager.getStringSync($r('app.string.test').id)
      } catch (error) {
        hilog.error(0x0000,'',`getStringSync failed. code=${error.code}, message=${error.message}`);
      }
      hiTraceMeter.finishTrace('getStringSyncAfter', 1)
    }
  
    build() {
      Column() {
        Row({ space: 5 }) {
          Column() {
            Image($r('app.media.chevron_left'))
              .width(16)
              .height(16)
          }
          .width(40)
          .height(40)
          .justifyContent(FlexAlign.Center)
          .backgroundColor('#E8E8E8')
          .borderRadius(40)
          .onClick(() => {
            this.getUIContext().getRouter().back({
              url: 'pages/Index'
            });
          })
  
          Text($r('app.string.get_str_of_id'))
            .fontSize(20)
            .fontWeight(700)
            .height(26)
        }
        .width('100%')
        .height(56)
        .margin({ top: 20 })
  
        TextArea({ text: this.message })
          .height('40%')
      }
      .height('100%')
      .width('100%')
      .padding(16)
      .backgroundColor('#F5F5F5')
    }
  }
  ```

**Result Comparison**

**Figure 11**Duration for obtaining data by resource object 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/wFHy32vnRW6kYe-xov6Ugw/en-us_image_0000002824005403.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=C27EBE39CF382C5B1C735F4D3F0BDBB1EDCAF9FBBB3BD0EE686EFDDD6C9E08DA)

**Figure 12**Duration for obtaining data by resource ID 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/xsq25haKRZuCbT4Qck94zg/en-us_image_0000002795405426.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDE9AD7CF4A83D79903C40C429FFB02F0F6AC5EDD24DB96C30A4A7A1E1A1C3FF)

If the **getStringSync** parameter is set to resource information, the operation lasts 1.956 ms, which is longer than the duration (0.071 ms) when this parameter is set to resource ID. This is because when the **resource** object is used to obtain resources, the copied object is obtained, and a deep copy occurs during the operation. The resource ID is used to obtain the subelement and directly obtain the reference of the original object. Therefore, the resource ID is preferred as the input parameter when a similar method is required.

This example shows that the performance of the same API varies with the usage mode. During development, you should prioritize APIs with lower execution overhead and optimized performance profiles to avoid performance problems such as delay, frame freezing, and frame loss.

**wordBreak** Attribute**

You are advised to use the [Code Linter scanning tool](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter) for code inspection, focusing specifically on the [@performance/hp-arkui-use-word-break-to-replace-zero-width-space](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-use-word-break-in-space) rule. If issues related to this rule are identified in the scan results, adjust your code by following the optimization suggestions provided in this section.

Zero-width space (ZWSP), a special Unicode character, is an invisible character with a width of zero and does not occupy any visible space. In a text processing system, although ZWSP is invisible, it exists in the text and can be used as a potential breakpoint. That is, a line can be disconnected at this position. The text can be wrapped at the position of ZWSP as required without affecting the integrity of the word.

Although ZWSP is useful in many cases, it also causes problems, especially in text processing and data cleaning. Ignoring these invisible characters may cause unexpected data errors, search failures, and data inconsistency. Therefore, it is important to understand and consider these invisible characters when processing text data from different sources.

Do not use zero-width space (\u200b) in the text component to set line break rules. You are advised to use [wordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#wordbreak11). wordBreak is better than zero-width space in terms of performance. For example, the recommended method is **Text(this.diskName).wordBreak(WordBreak.BREAK_ALL)**.

Common time-consuming APIs include [getInspectorByKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#getinspectorbykey9), [getInspectorTree](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#getinspectortree9), [sendEventByKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#sendeventbykey9), [sendTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#sendtouchevent9), [sendKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#sendkeyevent9), and [sendMouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#sendmouseevent9).

The preceding APIs are time-consuming. Therefore, you are advised to use them only in the app test phase.

#### Using Multi-Thread Capability

If a main thread faces time-consuming operations, using multi-thread capability is an efficient optimization method. By allocating time-consuming tasks to background threads for parallel execution, the main thread can continue to process other tasks, which ensures smooth and responsive apps. In this manner, a computing capability of the multi-core processor can be fully used, program execution efficiency can be improved, and a waiting time of a user can be reduced, thereby improving overall user experience.

**Scenario Case**

In the infinite list swiping scenario, data needs to be requested when the swiping is about to end. If the requested data is directly processed in the main thread, the swiping animation may be interrupted. The time-consuming callback function will directly block the main thread and cause frame freezing. If you use asynchronous execution to perform asynchronous calling, the callback function is still executed in the main thread, which also blocks UI drawing and rendering.

The following code is obtained based on the [waterfall use case](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#example-1-using-a-basic-waterflow-component). When the waterfall is about to end, the asynchronous function **mockRequestData** is called to obtain new data and write it to the data source. The asynchronous function **mockRequestData** is used to simulate time-consuming network requests. It reads data from **rawfile** directory, processes and returns the data.

```
build() {
  Column({ space: 2 }) {
    Row({ space: 5 }) {
      Column() {
        Image($r('app.media.chevron_left'))
          .width(16)
          .height(16)
      }
      .width(40)
      .height(40)
      .justifyContent(FlexAlign.Center)
      .backgroundColor('#E8E8E8')
      .borderRadius(40)
      .onClick(() => {
        this.getUIContext().getRouter().back({
          url: 'pages/Index'
        });
      })

      Text('Use asynchronous')
        .fontSize(20)
        .fontWeight(700)
        .height(26)
    }
    .width('100%')
    .height(56)
    .margin({ top: 20 })

    WaterFlow() {
      LazyForEach(this.dataSource, (item: number) => {
        FlowItem() {
          // ...
        }
        .onAppear(() => {
          // Add data in advance when you are about to hit the bottom
          if (item + 20 === this.dataSource.totalCount()) {
            // Simulate the time it takes for the network to acquire data
            this.mockRequestData().then((data: Item[]) => {
              for (let i = 0; i < data.length; i++) {
                this.dataSource.addLastItem();
              }
            })
          }
        })
        // ...
      }, (item: number) => item.toString())
    }
    // ...
  }
  .padding(16)
  .height('100%')
  .backgroundColor('#F5F5F5')
}

async mockRequestData(): Promise<Item[]> {
  let res: ResponseData = new ResponseData();
  // data.json is the local json data, which is about 20 MB in size, and simulates getting data from the network
  await this.getUIContext().getHostContext()!.resourceManager.getRawFileContent('data.json').then((data: Uint8Array) => {
    // parse json
    try {
      let str: string = buffer.from(data).toString();
      res = JSON.parse(str);
    } catch (error) {
      hilog.error(0x0000,'',`buffer.from failed. code=${error.code}, message=${error.message}`);
    }
  }).catch((error: BusinessError)=>{
    hilog.error(0x0000,'',`getRawFileContent failed. code=${error.code}, message=${error.message}`);
  });
  return dataToItem(res.data)
}
```

```
export class Item {
  url: string = '';
  id: number = 0;
  name: string = '';
  // ...
}
```

Capturing traces using the Profiler tool:

**Figure 13**Trace data without using multi-thread capability 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/pD5nGfukTBSt7StEBECvbQ/en-us_image_0000002823965413.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E1824B92DE3951C1EBD36109D84B99CB17EF55FCE0CB31F41212B4AABF91007)

As shown in the figure, long time consumed in the main thread directly causes obvious frame freezing in a swipe. The asynchronous callback function is executed by the main thread. Therefore, do not perform time-consuming operations in the callback function. You can use the built-in [@ohos.taskpool (Starting the Task Pool)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool) multi-thread capability of the system to hand over time-consuming tasks to sub-threads for execution, preventing the main thread from being blocked for a long time. The following is the optimized code after **TaskPool** is used:

```
build() {
  Column({ space: 2 }) {
    Row({ space: 5 }) {
      Column() {
        Image($r('app.media.chevron_left'))
          .width(16)
          .height(16)
      }
      .width(40)
      .height(40)
      .justifyContent(FlexAlign.Center)
      .backgroundColor('#E8E8E8')
      .borderRadius(40)
      .onClick(() => {
        this.getUIContext().getRouter().back({
          url: 'pages/Index'
        });
      })

      Text($r('app.string.use_async'))
        .fontSize(20)
        .fontWeight(700)
        .height(26)
    }
    .width('100%')
    .height(56)
    .margin({ top: 20 })

    WaterFlow() {
      LazyForEach(this.dataSource, (item: number) => {
        FlowItem() {
          // ...
        }
        .onAppear(() => {
          // Add data in advance when you are about to hit the bottom
          if (item + 20 === this.dataSource.totalCount()) {
            // Simulate the time it takes for the network to acquire data
            taskPoolExecute(this.UIContext).then((data: Item[]) => {
              for (let i = 0; i < data.length; i++) {
                this.dataSource.addLastItem();
              }
            })
          }
        })
        // ...
      }, (item: number) => item.toString())
    }
    // ...
  }
  .padding(16)
  .height('100%')
  .backgroundColor('#F5F5F5')
}
```

```
// The following methods are defined outside of the component
async function taskPoolExecute(UIContext: UIContext): Promise<Item[]> {
  let task: taskpool.Task = new taskpool.Task(mockRequestData, UIContext);
  let result: Item[] = [];
  try {
    result = await taskpool.execute(task) as Item[]
  } catch (error) {
    hilog.error(0x0000,'',`execute failed. code=${error.code}, message=${error.message}`);
  }
  return result;
}

@Concurrent
async function mockRequestData(context: Context): Promise<Item[]> {
  let res: ResponseData = new ResponseData();
  // data.json is the local json data, which is about 20 MB in size, and simulates getting data from the network
  await context.resourceManager.getRawFileContent('data.json').then((data: Uint8Array) => {
    // parse json
    try {
      let str: string = buffer.from(data).toString();
      res = JSON.parse(str);
    } catch (error) {
      hilog.error(0x0000,'',`buffer.from failed. code=${error.code}, message=${error.message}`);
    }
  }).catch((error: BusinessError)=>{
    hilog.error(0x0000,'',`getRawFileContent failed. code=${error.code}, message=${error.message}`);
  });
  let arr: Item[] = dataToItem(res.data);
  return arr;
}
```

**Figure 14**Trace data using multi-thread capability 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/jaWG8HsBQleji3MeJCBtuA/en-us_image_0000002795405434.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=F92E77C197722C6ACAEF9E6B203DC917A563910BDA2A86B3E170264C5A1A75AD)

As shown in the preceding figure, after the multi-thread capability **TaskPool** is used, the **getRawFileContent** task for obtaining resources in the main thread is transferred to the **TaskWorker** thread. This prevents the main thread from being blocked for a long time due to resource obtaining. However, the **TaskWorker** thread returns the result to the main thread. The main thread still takes some time to deserialize data. Then, search for the **H:Deserialize** flag in the swimlane diagram to view the deserialization duration of the main thread.

**Figure 15**Deserialization duration of the main thread 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/IGhiEoWmT_uferL4Silqgw/en-us_image_0000002823965421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A64946FCF48B12A242A2AE3D3E5ACC7C123E9EAA9B5513933FED90ED259F916)

As shown in the preceding figure, the main thread still takes 12 ms to deserialize the data returned by the **TaskWorker** thread, which exceeds the **Vsync** period (8.3 ms) of the current test device. As a result, the frame freezing may occur in the app. To solve the problem of time-consuming cross-thread serialization, the system provides the **@Sendable** decorator to implement memory sharing. You can use this decorator on the returned Item class to optimize the performance.

#### @Sendable Decorator

The **@Sendable** decorator can be used to transfer data by reference among multiple threads. The usage is as follows:

```
export class Item {
  url: string = '';
  id: number = 0;
  name: string = '';
  // ...
}
```

For details about the **@Sendable** decorator and its restrictions, see [Overview of Sendable Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable).

In the preceding sample code, **@Sendable** is used on the **Item** object returned by the **TaskWorker** thread. The system processes the class that uses **@Sendable** by sharing memory to reduce the deserialization overhead. The following figure shows the captured trace data.

**Figure 16**Deserialization duration of the main thread after the @Sendable decorator is used 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/jciqOUTqREiDwtQfmvOErw/en-us_image_0000002795565366.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F490BA7A3708EF3E0B492FC9CFFA71E769B2C7BD2CC0881D2F173CC8DEFAF0B)

As shown in the figure, the deserialization duration is shortened from 12 ms to 1.6 ms, which significantly shortens the blocking time of the main thread. Therefore, if the main thread needs to deserialize a large amount of data returned by other threads, you can use the **@Sendable** decorator to shorten the time consumed by the main thread.

During development, some time-consuming tasks are executed in the main thread, which may block UI rendering and cause performance problems such as frame freezing and frame loss. The optimization roadmap is as follows:

- Avoid redundant logs, trace data, and system callback without service operations in the officially released version.
- Do not perform time-consuming operations in high-frequency callback scenarios.
- Do not use time-consuming APIs. The performance of the same API varies with the usage mode. You should select APIs that are less time-consuming and have better performance.
- Use multi-thread capability to transfer some necessary time-consuming operations to sub-threads to shorten the blocking time of the main thread.
- Use the @Sendable decorator to improve the efficiency of data transmission and synchronization between threads if a large amount of data is exchanged among the main thread and other threads.

#### Sample Code

[Optimization for Time-Consuming Operations in the Main Thread](https://gitcode.com/HarmonyOS_Samples/BestPracticeSnippets/blob/master/AvoidTimeComsume/README_EN.md)
