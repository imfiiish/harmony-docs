---
title: "Frame-based Rendering in Heavy-Load Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-dispose-highly-loaded-component-render
fileName: bpta-dispose-highly-loaded-component-render
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing UI Rendering Performance"
updated: "2026-11-23 13:53:08"
---
# Frame-based Rendering in Heavy-Load Scenarios

#### Overview

In app development, a complex list structure with many components per item leads to deep nesting, which increases component load and rendering time.

In this case, a large amount of data is loaded at a time when the list item is transitioned or the list is swiping. The frame-based rendering method divides the data loaded to a frame into multiple frames for loading. However, frame-based rendering requires you to calculate the amount of data to be loaded in each frame, which is complex. Therefore, this method is recommended only when necessary.

#### Implementation Principles

#### Principles

When multiple components with different features are rendered in a single frame, a large number of Graphics Pipelines are also created. As a result, the entire flush phase and even the single frame rendering will take a long time. In this scenario, you can calculate the number of frames to be loaded and the data to be loaded in each frame in advance based on the actual service logic, app page layout, and data volume. When the app page is loaded and drawn, the frame callback listener is used to modify state variables or supplement data to the data structure based on the page layout. The rendering data to be processed in each frame is calculated and set to ensure that only the preset data is processed in each frame. With the preset frame callback listener, components can be loaded by frame based on the state variable or data structure. In this way, data originally loaded in one frame is distributed to a plurality of frames for loading, thereby effectively reducing time consumed by the first frame and avoiding frame freezing of the first frame. As shown in the following figure, a frame of data is split into three frames.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/SS-C45bRQMOF_vBco_FACw/en-us_image_0000002823964473.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDCB40FFE9CDB17A8DFC63AF108F88171069FCD27C8934408757D207BD8D187C)

#### Implementation

In high-load scenarios, the key operation of frame-based rendering is to split data into frames for loading. However, when new data is loaded, the existing data may be drawn again. Therefore, a proper page layout is required to avoid redrawing. You can use the **if** or **ForEach** method to implement the layout. The update mechanisms of the two methods are as follows:

- The if update mechanism is used to determine the condition based on the state. If the branch does not change, the conditional rendering statement is not updated.
- During ForEach non-initial rendering, verify whether the newly generated key value already exists in the previous rendering. If the key value does not exist, a component is created. If the key value exists, the component corresponding to the key value is rendered instead of being created.

Therefore, the foregoing two methods do not cause redrawing when data is gradually loaded by frame. During page layout, you can set the width and height of the external container component that is rendered by frame. In this way, the component does not trigger the re-measurement process, and the width and height of the component are not recalculated, avoiding re-rendering caused by the size change of the external container. For details, see [Layout Optimization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-optimization-guidance).

To gradually increase page data after page re-rendering, you can call the [@ohos.graphics.displaySync (Variable Frame Rate)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-displaysync) API provided by ArkTS and specify the data refresh time through the Vsync signal to control the frame rate of the rendered content. You need to first use **aboutToAppear()** on the UI to add a frame callback listener and enable the listener. When the Vsync signal changes, the frame callback is triggered to execute the app logic, calculate the data loaded in each frame, and change the ViewModel data. After the ViewModel data is changed, the page or component is driven to execute **build()**, use **if** or **ForEach** to perform iterative rendering in frames to draw the UI, and control the refresh range. Finally, you can stop frame callback listener in **aboutToDisappear()**.

The following figure shows the operation process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/RYBwoqenQgaclvGjd0A06w/en-us_image_0000002795404482.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E9BC1750F8CBDF0EE034C0CA189E0B074E3726431030B4C2650003FB1566B8E)

#### Transition Scenario

Due to service requirements, when a new page is displayed from the current page, a transition animation is played, and data required by the new page is loaded in the first frame of the animation. If there is a large amount of data, the response latency of the first animation frame is prolonged. As a result, the playback of subsequent animation frames is delayed. The following figure shows the transition process from one page to a new page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/jysHd5mvTD-MoJetkJbq9A/en-us_image_0000002795404484.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8967B8AE61D0F00AFA3B81104B797B7E5BC8C84CCEB34383B982A4D6486BCEF0)

#### Solution

To solve frame freezing occurred when a large amount of data is loaded at a time during transition, use the frame-based rendering method to split the data into multiple parts and load them in batches.

Splitting frames in the transition scenario: During the transition, the data of a new page is loaded in the first frame of the animation. The frame splitting policy is used to split the data loaded in the first frame and load the data in the subsequent frames. After the new page is opened, only two list items are displayed in the list. Therefore, two data records are displayed in the first frame, the remaining buffered data may be loaded in the second frame. This method shortens the response time of the first frame of the animation, but prolongs the completion latency of the transition animation.

The following figure shows the effect of the transition scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/o5qXLpGBS0SVFRv4qlY5jg/en-us_image_0000002795404478.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=D07A72AD44BF632071486A927828CC8EC9C53BA1D6010E3999A027D877131CE4)

Before frames are split, all data of the cascading component, the list viewpoint area, and the buffer area is loaded in the first frame of the transition animation. After frames are split, the data of the cascading component and the first two items of the list is loaded in the first frame, and the list data of the buffer area is loaded in the second frame. The following figure shows the diagram before and after splitting frames.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/Rwt38cCiStGE0YhG7Ezjow/en-us_image_0000002795564418.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=84C515C1E2F61B1CDA55F0906DE5785B0F80ED1E71BD4614206D876AEFCE1EB1)

#### Common Code

Generally, all data is loaded at a time in the custom list component to update all list items.

```
@Component
export struct TransitionScene {
  private productData: ProductDetailSource = new ProductDetailSource();

  aboutToAppear(): void {
    this.productData.getProductData();
  }

  build() {
    WaterFlow() {
      LazyForEach(this.productData, (item: ProductDetailModel) => {
        FlowItem() {
          // ...
        }
      }, (item: ProductDetailModel) => item.id.toString())
    }
    // ...
  }
}
```

In this code snippet, the **aboutToAppear()** interface is called back when the component is about to appear, data is put into **productData**, and the data is loaded through waterfall. According to the trace diagram, the first frame of the transition animation takes about 21 ms after compilation and running. This is because all data records are placed in the waterfall when the page is accessed. In the 235970 frame, the size of each child component needs to be calculated. As a result, the response time increases.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/l7GW2w-yT1CZnLFMhZ0I_Q/en-us_image_0000002824004459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=684871ADBC52A914462880511179885ED226BB20B023FDA51A99741C2798E06D)

- The preceding figure shows the trace diagram of the Profiler tool in DevEco Studio, which is used to analyze the performance of the frame.
- Actual TimeLane: The orange block 235970 indicates the process of rendering the first frame of the page, and the orange block 235972 indicates the process of rendering the second frame.
- Slice Details: displays the rendering of each frame of the app. Duration indicates the time taken to render a frame. As shown in the preceding figure, the first frame takes 21 ms, and the second frame takes 4 ms.
- For details about the frame analysis in the trace diagram, see Frame Analysis.

#### Optimization Code

Add the frame callback of **displaySync** to the **aboutToAppear()** API and split the data for loading.

```
@Entry
@Component
struct TransitionScene {
  @State currentIndex: number = 0;
  private readonly LIST_SPACE: number = 10;
  private readonly FRAME_60: number = 60;
  private readonly FRAME_120: number = 120;
  private readonly SWIPER_CACHE: number = 2;
  private readonly HORIZONTAL_LIST_CACHE: number = 2;
  private swiperDataSource: SwiperDataSource = new SwiperDataSource();
  private midListDataSource: MidListDataSource = new MidListDataSource();
  private productDetailSource: ProductDetailSource = new ProductDetailSource();
  private displaySync: displaySync.DisplaySync | undefined = undefined;
  private frame: number = 1;

  aboutToAppear(): void {
    this.swiperDataSource.getProductData();
    this.midListDataSource.getProductData();

    // Creating a DisplaySync Object
    this.displaySync = displaySync.create();

    // Set the expected frame rate
    let range: ExpectedFrameRateRange = {
      expected: this.FRAME_120,
      min: this.FRAME_60,
      max: this.FRAME_120
    };
    this.displaySync.setExpectedFrameRateRange(range);

    // Add Frame Callback
    this.displaySync.on('frame', () => {
      if (this.frame === 1) {
        hiTraceMeter.startTrace('firstFrame', 1);
        this.productDetailSource.getProductData(0, 2);
        this.frame += 1;
        hiTraceMeter.finishTrace('firstFrame', 1);
      } else if (this.frame === 2) {
        hiTraceMeter.startTrace('secondFrame', 2);
        this.productDetailSource.getProductData(2, 10);
        hiTraceMeter.finishTrace('secondFrame', 2);
        this.frame += 1;
        this.displaySync?.stop();
      }
    });

    // Enable frame callback listening
    this.displaySync.start();
  }

  aboutToDisappear(): void {
    if (this.displaySync) {
      this.displaySync.stop();
      this.displaySync.off('frame');
      this.displaySync = undefined;
    }
  }

  build() {
    Column() {
      Search({ placeholder: $r('app.string.search_title') })
      this.typeSwiper();
      this.typeList();
      this.typeWaterFlow();
    }
    .padding({
      left: 16,
      right: 16
    })
  }
```

In the code, the **aboutToAppear()** API does not load all data at a time. Instead, the data is split and loaded twice in the frame callback. After the compilation and running, the trace diagram shows that the first frame of the animation takes 12 ms. Compared with the code before optimization, it is not the first frame that takes a large amount of time. Instead, the subsequent animation frames consume a certain amount of time. If there is more data, it can be split for more times. Data that does not directly appear on the screen is loaded in the second or third frame, which shortens the response latency of the first frame.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/b3cVuK-qTOu5cBIhX_VZfg/en-us_image_0000002795404488.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD47E4D089F686199D60165F5A66BFEC3FA39EE0B6C91152821008B838E28978)

The following table lists the data obtained before and after framing.

| Splitting Frames | Before Splitting Frames | After Splitting Frames |
| --- | --- | --- |
| Time consumed by the first frame | 21 ms | 12 ms |
| Time consumed by the second frame | 4 ms | 13 ms |

After frame splitting, the first frame and the second frame of the animation are 12 ms and 13 ms respectively. If the expected frame rate is still not reached, you can continue to split the data.

#### Sliding Scenario

In the calendar app, all days of each month, including the Gregorian calendar and lunar calendar, need to be loaded in a list. In this way, a large amount of data is loaded in an ItemView reusable component. When the list slides, new data is set through the **aboutToReuse()** interface of the reusable component. As a result, all components in the ItemView are refreshed at the same time, which may cause frame loss and frame freezing.

#### Solution

If a large amount of data is loaded at a time and a large number of components are refreshed, frame freezing and frame loss occur. To solve these problems, reduce the amount of data loaded at a time. However, due to service requirements, the total amount of data to be loaded and the number of components to be drawn cannot be reduced. In this case, frame-based rendering can be used.

Splitting frames in the swiping scenario: Reuse the **ItemView** component in the swiping calendar list. The number of days in each month is updated, including the lunar calendar and solar calendar. All days are updated at a time. The data volume is large. You can use the framing policy to split the date data of each month. Only the data of five days is updated in one frame. When the **ForEach** component is used to cycle the number of days in each month, only data of five days is updated at a time. The **ForEach** component updates the number of days based on the key value to avoid updating all data in a frame. This method can split data into multiple frames for loading. However, operations are troublesome, you need to calculate an amount of data to be loaded in a frame based on an actual situation, and maintenance is complex.

The following figure shows the effect of the swiping scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/OwYZTM9XT5qahctSN3f00Q/en-us_image_0000002795404490.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=A25A2086DCAC9B43F7117334622F333237DBD6EE946D7560F01E3BC02265C626)

The following figure shows the diagram before and after splitting frames.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/o9MGGu2KSR2O6VQr-nFjwQ/en-us_image_0000002795564418.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=061BB38158B4FAEF0F3530918E80232F3B74C1915961B0515C8855C28945AFD7)

#### Common Code

Generally, new data is set in **aboutToReuse()** and all components are drawn at a time.

```
@Reusable
@Component
export struct DateItemView {
  @State monthItem: Month = {
    month: '',
    num: 0,
    days: [],
    lunarDays: [],
    year: 0
  };
  // ...
  aboutToReuse(params: Record<string, Object>): void {
    hiTraceMeter.startTrace('reuse_' + (params.monthItem as Month).month, 1);
    this.monthItem = params.monthItem as Month;
    hiTraceMeter.finishTrace('reuse_' + (params.monthItem as Month).month, 1);
  }

  build() {
    Flex({ wrap: FlexWrap.Wrap }) {
      // ...
      ForEach(this.monthItem.days, (day: number, index: number) => {
        // ...
      }, (index: number): string => index.toString())
    }
    // ...
  }
}
```

In the preceding code, the data of a month is directly set to the state variable **monthItem** in the **aboutToReuse()** API of **ItemView** through component reuse. In this way, the following Flex receives the state variable change notification and updates the data in the component. After the compilation and running, go to the calendar page, slide the list to the bottom, and analyze the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/BdnqYxtlSTmVsPA1RJusvA/en-us_image_0000002823964467.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF7BC2189BBE8AF88AE64259BCAC098D316614BFEDA9351339F26349367CD8CD)

- After selecting 146272 in the Actual Timeline (render_service) tag, you can see that it is associated to 209136 and 209137 in the Actual Timeline (example.display) tag. That is, the exception at the RenderService layer is caused by the operations in the first two frames at the app layer.
- As shown in the tag indicated by tag 2, the aboutToReuse API is called in 209135. The system initiates the rendering process during component reuse. The aboutToReuse API stores all data of a month to the reused component, the data in all Text components used to display the date is updated (tag 3, diffIndexArray.length: 35, indicating that there are 35 different elements). As a result, the size of 35 child components needs to be calculated for 209136 (tag 1). As a result, the rendering time of 146272 is prolonged.
- Frame loss does not occur when a list contains a small amount of data because the frame extension time is short and thus impact on the frame rate is slight. However, things are different when the data volume in a list is large, frame loss occurs due to excessive extended frames.

#### Optimization Code

Use the frame callback method in **displaySync** to split data into each frame for loading and drawing. You only need to modify the data loading mode in the custom child component **ItemView** in the frame callback.

Create a **displaySync** object when **ItemView** is used for the first time. And set the expected frame rate, add a frame callback listener, and enable the listener.

```
@Reusable
@Component
export struct DateItemView {
  // ...
  aboutToAppear(): void {
    hiTraceMeter.startTrace('appear_', 1);
    this.displaySync = displaySync.create();
    const range: ExpectedFrameRateRange = {
      expected: 120,
      min: 60,
      max: 120
    };
    this.displaySync.setExpectedFrameRateRange(range);
    this.displaySync.on('frame', () => {
      // ...
    });
    this.displaySync.start();
    this.temp.push(this.monthItem);
    hiTraceMeter.finishTrace('appear_', 1);
  }
  // ...
}
```

Add the code for updating data to the listener. In this example, the data update of each month is split for loading. The first step is to update the monthly data and calculate the total execution steps. And the last step is to clear the count data o facilitate the next data writing. Other steps to be executed vary according to the amount of data loaded each time.

```
if (this.temp.length > 0) {
  if (this.step === 0) {
    // Step 1: Add the monthly data and calculate the maximum number of frames required to complete the data operation.
    hiTraceMeter.startTrace('reuse_' + this.step, 1);
    this.month = this.temp[0].month;
    this.monthNumber = this.temp[0].num;
    this.maxStep = this.maxStep + Math.ceil(this.temp[0].days.length / this.MAX_EVERY_FRAME);
    hiTraceMeter.finishTrace('reuse_' + this.step, 1);
    this.step += 1;
  } else if (this.step === this.maxStep - 1) {
    // Final step: Initialize partial count data.
    this.temp = [];
    this.step = 0;
    this.maxStep = 2;
  } else {
    hiTraceMeter.startTrace('reuse_' + this.step, 1);
    const start: number = this.MAX_EVERY_FRAME * (this.step - 1);
    const end: number = (this.MAX_EVERY_FRAME * this.step) > this.temp[0].days.length ?
      this.temp[0].days.length : this.MAX_EVERY_FRAME * this.step;
    for (let i = start; i < end; i++) {
      this.days[i] = this.temp[0].days[i];
      this.lunarDays[i] = this.temp[0].lunarDays[i];
    }
    hiTraceMeter.finishTrace('reuse_' + this.step, 1);
    this.step += 1;
  }
}
```

Put the data into the array in the **aboutToReuse** API for executing data update in the frame callback.

```
aboutToReuse(params: Record<string, Object>): void {
  hiTraceMeter.startTrace('reuse_' + (params.monthItem as Month).month, 1);
  this.temp.push(params.monthItem as Month);
  hiTraceMeter.finishTrace('reuse_' + (params.monthItem as Month).month, 1);
}
```

According to the following trace diagram, in frame 211618, the **aboutToReuse** API is called to put the data into a **temp** array. Since the data in the reuse component is not updated, the frame is not extended.

In frame 211619, the data in the reused component is updated gradually. The month and week data is updated in the first frame. However, the data in the current reused component is not updated in the previous frame (211618). Therefore, the component does not need to be drawn in frame 211619. As a result, this frame still takes a short time.

According to the code, the date data of five days is stored in frame 211620. Only two data records are set for the previous frame (211619), and only one data record is updated. Therefore, the drawing time of this frame does not time out.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/l4y-WaiVQIOp4kdC9kicGw/en-us_image_0000002824004453.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=567E9C157A9FA9021CCA3F4C24700D91D6FB3761E9F62ECBC24C00E6193DA5D2)

Being similar to the previous frame (211620), the date data of five days is updated in frame 211621, and the sizes of the five Text components (tag 1) whose data is updated in frame are re-measured. The measurement of other components is skipped (tag 2) because their data does not change.

Things are similar in the subsequent frames. Only the data of five days is put each time, and the Text component associated with the data set in the previous frame is updated. Because fewer components are updated at a time, each frame can be drawn almost within the specified time (120 frames per second, that is, 8 ms per frame), and fewer extended frames occur. In this way, no frame loss occurs regardless of the amount of data contained in the list.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/kcfLIkJbQB2cJWv3O6xL1g/en-us_image_0000002823964479.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=B39EE03751565FA13BFF0BA90BF1DA171AD45748F044AE11DFA12AE1B8F1CDEE)

| Splitting Frames | Before Splitting Frames | After Splitting Frames |
| --- | --- | --- |
| Rendering frame rate | 113 FPS | 120 FPS |
| Frame loss rate | 5.8% | 0% |

When using **displaySync**, you are advised not to set **expected**, **min**, and **max** in **ExpectedFrameRateRange** to **120**. Otherwise, the variable frame rate mechanism of the system will be affected, unnecessary load will be generated, and the performance and power consumption of the entire system will be compromised. For details, see [Scenario-based Strategies](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-ltpo-description#section12516101118180).

#### Summary

According to the sample code and optimization process, when the component reuse function is adopted in the list, frame loss may occur if all components are loaded at a time. When the volume of data to be loaded is small, the prolonged duration of single-frame drawing does not cause frame loss. However, when the volume of data to be loaded increases, the impact of frame extension is obvious. Based on actual service requirements, the frame splitting policy can effectively reduce the occurrence of extended frames, thereby reducing the performance issues caused by frame loss.

#### Sample Code

- Application UI Optimization Based on Frame-based Rendering
