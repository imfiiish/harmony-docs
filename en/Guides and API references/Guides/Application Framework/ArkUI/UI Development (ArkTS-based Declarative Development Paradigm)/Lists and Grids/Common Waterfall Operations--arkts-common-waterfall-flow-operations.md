---
title: "Common Waterfall Operations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-waterfall-flow-operations
fileName: arkts-common-waterfall-flow-operations
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Lists and Grids"
updated: "2026-12-02 11:51:13"
---
# Common Waterfall Operations

#### Overview

In app development, you may need to present content in a waterfall layout on certain pages, such as image news feeds or product listing pages. This layout arranges elements from top to bottom, creating a staggered UI effect. This topic introduces common operations on waterfall layouts to help you efficiently build desired waterfall layout effects.

#### Waterfall Layout

#### **Grouped staggered arrangement**

In typical waterfall layout development scenarios, the primary implementation method achieves a layout effect similar to the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/Z385VFiSQB6wkgfKlySIvw/en-us_image_0000002800269038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=72E3E157037BC8D7F5A21F4B341A6CBA5E3356CE562AF448366BE2089C91CFED)

To achieve the staggered group effect shown in the preceding figure, you need to create multiple **SectionOptions** and override the return value of the [onGetItemMainSizeByIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#getitemmainsizebyindex12) method. The complete code is as follows:

```
import { CommonConstants } from "../common/constants/CommonConstants";
import { SectionsWaterFlowDataSource } from "../model/SectionsWaterFlowDataSource";

// ...
@Entry
@Component
struct SectionOptionsUsePage {
  // ...
  dataSource: SectionsWaterFlowDataSource = new SectionsWaterFlowDataSource();
  private itemHeightArray: number[] = [];
  sectionMargin: Margin = {
    top: 8,
    left: 16,
    bottom: 0,
    right: 16
  }
  @State sections: WaterFlowSections = new WaterFlowSections();
  @StorageProp(CommonConstants.AS_KEY_STATUS_BAR_HEIGHT) statusBarHeight: number = 0;
  oneColumnSection: SectionOptions = {
    itemsCount: 3,
    crossCount: 1,
    margin: this.sectionMargin,
    onGetItemMainSizeByIndex: (index: number) => {
      return 120;
    }
  }
  twoColumnSection: SectionOptions = {
    itemsCount: 2,
    crossCount: 2,
    margin: this.sectionMargin,
    onGetItemMainSizeByIndex: (index: number) => {
      return 160;
    }
  }
  dataSection: SectionOptions = {
    itemsCount: 20,
    crossCount: 2,
    margin: this.sectionMargin,
    onGetItemMainSizeByIndex: (index: number) => {
      return this.itemHeightArray[index % 100];
    }
  }

  // ...

  aboutToAppear(): void {
    this.setItemSizeArray();
    this.initSections();
  }

  initSections(): void {
    let sectionOptions: SectionOptions[] = [];
    let count: number = 0;
    let oneOrTwo: number = 0;
    let dataCount: number = this.dataSource.totalCount();
    while (count < dataCount) {
      if (dataCount - count < 96) {
        this.dataSection.itemsCount = dataCount - count;
        sectionOptions.push(this.dataSection);
        break;
      }
      if (oneOrTwo++ % 2 === 0) {
        sectionOptions.push(this.oneColumnSection);
        count += this.oneColumnSection.itemsCount;
      } else {
        sectionOptions.push(this.twoColumnSection);
        count += this.twoColumnSection.itemsCount;
      }
    }
    this.sections.splice(0, 0, sectionOptions);
  }

  build() {
    Column({ space: 0 }) {
      Row() {
        Text($r('app.string.section_sort'))
          .width('100%')
          .fontSize(24)
          .fontWeight(FontWeight.Bold)
          .margin({ top: '18vp', left: '16vp', bottom: '8vp' })
      }

      WaterFlow({ scroller: this.scroller, sections: this.sections }) {
        // ...
      }
      .cachedCount(12)
      .columnsGap(8)
      .rowsGap(8)
      .width('100%')
      .height('100%')
      .layoutWeight(1)
    }
    .padding({
      top: this.statusBarHeight
    })
  }
}
```

1. When the grouped hybrid layout is adopted, the columnsTemplate and rowsTemplate properties are ignored.
2. The grouped hybrid layout does not support setting a standalone footer. If the footer component is required, use the last section as a footer instead.
3. When implementing section grouping, ensure that the total number of data items in WaterFlow exactly matches the sum of all itemCount values defined in the sections. A mismatch may result in a blank page.

#### **Custom Height**

The height of a flow item in **WaterFlow** is determined by the return value of the [onGetItemMainSizeByIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#getitemmainsizebyindex12) method in **SectionOptions**. The **index** parameter indicates the index position of the flow item.

```
import { SectionsWaterFlowDataSource } from "../model/SectionsWaterFlowDataSource";

// ...
@Entry
@Component
export struct CustomItemHeightPage {
  // ...
  @State sections: WaterFlowSections = new WaterFlowSections();
  sectionMargin: Margin = {
    top: 8,
    left: 0,
    bottom: 0,
    right: 0
  };
  oneColumnSection: SectionOptions = {
    itemsCount: 3,
    crossCount: 1,
    columnsGap: 5,
    rowsGap: 10,
    margin: this.sectionMargin,
    onGetItemMainSizeByIndex: (index: number) => {
      return 120;
    }
  };
  // ...
}
```

#### **Sticky Headers in Waterfall Layout**

In certain development scenarios, you may want part of the content in **WaterFlow** to initially scroll upward and then stick to the top. Below is how the component looks with the spherical effect applied.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/uhO3tOdPTiSUOF807UtLdQ/en-us_image_0000002800109100.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2887DFE6037E1793C7D60A92B095FB28C328944B51735FC136F72DA0648EB375)

To achieve the effect shown in the preceding figure, you need to reserve a position for the sticky header in the **WaterFlow** group and listen for the **WaterFlow** scrolling event. The position of the sticky header is determined by the scroll offset of **WaterFlow**, enabling it to move synchronously with **WaterFlow**. Once the sticky header reaches the top of the container, it becomes fixed in place. The complete code is as follows:

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { CommonConstants } from '../common/constants/CommonConstants';
import MediaItem, { ItemType } from '../model/MediaItem';
import { StickyWaterFlowDataSource } from '../model/StickyWaterFlowDataSource';

const TAG: string = 'StickOnTopPage';

// ...
@Component
export struct StickyPage {
  // ...
  @State scrollOffset: number = 0;
  private stickItemHeight: number = 90;
  sectionMargin: Margin = {
    top: 8,
    left: 16,
    bottom: 0,
    right: 16
  };
  oneColumnSection: SectionOptions = {
    itemsCount: 3,
    crossCount: 1,
    margin: this.sectionMargin,
    onGetItemMainSizeByIndex: (index: number) => {
      if (index === 1) {
        return this.stickItemHeight;
      } else {
        return 200;
      }
    }
  };
  twoColumnSection: SectionOptions = {
    itemsCount: 2,
    crossCount: 2,
    margin: this.sectionMargin,
    onGetItemMainSizeByIndex: (index: number) => {
      return 250;
    }
  };

  // ...
  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      WaterFlow({ scroller: this.scroller, sections: this.sections }) {
        LazyForEach(this.dataSource, (item: MediaItem) => {
          FlowItem() {
            FlowVideoItem({ item: item })
          }
          .width('100%')
          .backgroundColor(Color.White)
        }, (item: MediaItem) => item.id.toString())
      }
      .cachedCount(12)
      .columnsTemplate('1fr 1fr')
      .columnsGap(8)
      .rowsGap(8)
      .width('100%')
      .height('100%')
      .layoutWeight(1)
      .onWillScroll((offset: number) => {
        this.scrollOffset = this.scroller.currentOffset().yOffset + offset;
      })

      Stack() {
        // ...
      }
      .width('100%')
      .height(100)
      .backgroundColor(Color.White)
      .hitTestBehavior(HitTestMode.Transparent)
      .position({ x: 0, y: this.scrollOffset >= 210 ? 0 : 210 - this.scrollOffset })
    }
  }
}

// ...
```

#### **Dynamic Column Adjustment**

In app development, you may need to implement the functionality for users to switch between list mode and waterfall mode, or to make the layout adapt to changes in screen width. A common solution for such requirements is to dynamically adjust the number of columns in the waterfall layout. You are advised to adopt the sliding window mode for the waterfall layout to achieve faster column switching. For details, see [Dynamically Adjusting the Column Count](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-waterflow#dynamically-adjusting-the-column-count).

#### Scrolling Operations in Waterfall Layout

#### Scrolling Performance Optimization

When users scroll up or down in a waterfall layout, it dynamically loads data, allowing it to display a large amount of data. Sub-elements of different sizes will lead to excessive performance consumption in measurement and rendering. For example, in actual development, when the amount of data in the waterfall layout is too large, issues such as slow rendering speed, frame drops during scrolling, and high memory usage may occur, which directly affect the user operation experience. To solve these performance problems that may occur during development, you are advised to refer to [Optimizing Frame Loss for Waterfall Loading](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-waterflow-performance-optimization#section088318458314).

#### Automatic Playback When Scrolling Stops

In some development scenarios, you may want to implement automatic video playback in the waterfall flow when it stops scrolling, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/bEzn3zXQQ7GfbtOtnR6o2A/en-us_image_0000002828548995.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3CB4977ACC04F82E7AB5557A990F1936CD2BADB5AF884DC5C65B5E4C3CCDCBF)

To achieve the preceding effect, you can use the [onVisibleAreaChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#onvisibleareachange) method of the component to listen to the component display status and control the video playback or pause. The complete code is as follows:

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { CommonConstants } from '../common/constants/CommonConstants';
import MediaItem, { ItemType } from '../model/MediaItem';
import { StickyWaterFlowDataSource } from '../model/StickyWaterFlowDataSource';

const TAG: string = 'FlowItemAutoPlayPage';

@Component
struct FlowVideoItem {
  @Prop item: MediaItem;
  controller: VideoController = new VideoController();

  aboutToReuse(params: Record<string, MediaItem>): void {
    this.item = params.item as MediaItem;
  }

  build() {
    if (this.item.type === ItemType.VIDEO) {
      Stack({ alignContent: Alignment.BottomStart }) {
        Video({ src: this.item.videoUri, previewUri: this.item.videoCover, controller: this.controller })
          .controls(false)
          .muted(true)
          .loop(true)
          .borderRadius(8)
          .onVisibleAreaChange([0.0, 1.0], (isVisible: boolean, currentRatio: number) => {
            if (isVisible && currentRatio >= 1.0) {
              this.controller.start();
            }
            if (!isVisible || currentRatio < 1.0) {
              this.controller.pause();
            }
          })
        Text('NO. ' + (this.item.id + 1))
          .fontSize(12)
          .fontColor(Color.White)
          .margin({
            left: 8,
            bottom: 4
          })
      }
    } else {
      // ...
    }
  }
}

// ...
```

In the sample code, the screen contains only one video. If the screen contains multiple videos and the first video that is completely displayed needs to be played when the scrolling stops, you can use the [onScrollIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#onscrollindex11) method of **WaterFlow** to implement the related logic.

#### Waterfall Data Update

#### **Pull-to-Refresh**

Certain app scenarios may require you to implement the pull-to-refresh feature, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/DXxx2VdBQOivc4-CMFLmWw/en-us_image_0000002828668923.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=00154B6D81A6BEDC1FB7270E13CE499D3A9865314A122F4095B65EB814480EB0)

To implement the preceding effect, use the **Refresh** component. Specifically, use the **Refresh** component for pull-down operations and bind it to the container component that displays the loading animation. Then, update the data in the [onRefreshing()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#onrefreshing) event. The complete code is as follows:

```
import { hilog } from "@kit.PerformanceAnalysisKit";
import { CommonConstants } from "../common/constants/CommonConstants";
import { SectionsWaterFlowDataSource } from "../model/SectionsWaterFlowDataSource";

const TAG: string = 'DataUpdateAndAnimationPage';

// ...
@Entry
@Component
struct DataUpdateAndAnimationPage {
  @State isRefreshing: boolean = false;
  @State currentItem: number = -1;
  // ...
  @Builder
  headerRefresh(): void {
    Column() {
      LoadingProgress()
        .color(Color.Black)
        .opacity(0.6)
        .width(36)
        .height(36)
    }
    .justifyContent(FlexAlign.Center)
  }

  refresh(): void {
    this.currentItem = -1;
    setTimeout(() => {
      this.dataSource.dataArray = [];
      let value: number = Math.floor(Math.random() * 100);
      for (let i: number = 0; i < 100; i++) {
        this.dataSource.dataArray.push(i + value);
        this.dataSource.notifyDataAdd(i);
      }
      this.oneColumnSection.itemsCount = 3;
      this.oneColumnSection.crossCount = 1;
      this.twoColumnSection.itemsCount = 2;
      this.twoColumnSection.crossCount = 2;
      this.dataSection.itemsCount = 95;
      this.dataSection.crossCount = 2;
      this.sections.update(0, this.oneColumnSection);
      this.sections.update(1, this.twoColumnSection);
      this.sections.update(2, this.dataSection);
      this.isRefreshing = false;
    }, 2000);
  }

  loadMore(last: number): void {
    setTimeout(() => {
      let totalCount: number = this.dataSource.totalCount();
      if (last + 20 >= totalCount) {
        for (let i: number = 0; i < 20; i++) {
          this.dataSource.addLastItem();
        }
        this.dataSection.itemsCount += 20;
        this.sections.update(2, this.dataSection);
      }
    }, 1000);
  }

  // ...
  build() {
    Column({ space: 0 }) {
      Row() {
        Text($r('app.string.pull_down_refresh'))
          .width('100%')
          .fontSize(24)
          .fontWeight(FontWeight.Bold)
          .margin({ top: '18vp', left: '16vp', bottom: '8vp' })
      }

      Refresh({ refreshing: $$this.isRefreshing, builder: this.headerRefresh() }) {
        // ...
        .onScrollIndex((first: number, last: number) => {
          this.loadMore(last);
        })
      }
      .refreshOffset(56)
      .onRefreshing(() => {
        this.refresh();
      })
    }
    .padding({
      top: this.statusBarHeight
    })
  }
}
```

#### **Pull-Up-to-Load-More**

**WaterFlow** uses the [onReachEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#onreachend) or [onScrollIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#onscrollindex11) callback to implement the function of loading more data.

1. When data is loaded via onReachEnd, new data is fetched only after all existing data in the data source has been rendered. This approach often results in a noticeable loading animation, requiring users to wait for the new data to load before continuing to browse.
2. Compared with the onReachEnd method, onScrollIndex can preload data when the user scrolls near the bottom, enabling a seamless browsing experience. For example, data loading should only be triggered when the index of the last visible component plus 20 equals the total number of items in the data source. This prevents unnecessary data loading on every index change. You are advised to perform this operation in the onScrollIndex callback so that the waterfall flow starts to load data before the bottom is reached. This improves user experience and ensures that users are unaware of the data loading process.
  ```
  import { hilog } from "@kit.PerformanceAnalysisKit";
  import { CommonConstants } from "../common/constants/CommonConstants";
  import { SectionsWaterFlowDataSource } from "../model/SectionsWaterFlowDataSource";
  
  const TAG: string = 'DataLoadMorePage';
  
  // ...
  @Entry
  @Component
  struct DataLoadMorePage {
    @State sections: WaterFlowSections = new WaterFlowSections();
    dataSource: SectionsWaterFlowDataSource = new SectionsWaterFlowDataSource();
    // ...
    build() {
      Column({ space: 0 }) {
        Refresh({ refreshing: $$this.isRefreshing, builder: this.headerRefresh() }) {
          WaterFlow({ scroller: this.scroller, sections: this.sections }) {
            // ...
          }
          .cachedCount(12)
          .columnsGap(8)
          .rowsGap(8)
          .width('100%')
          .height('100%')
          .layoutWeight(1)
          .onScrollIndex((first: number, last: number) => {
            let totalCount: number = this.dataSource.totalCount();
            if (last + 20 >= totalCount) {
              for (let i: number = 0; i < 20; i++) {
                this.dataSource.addLastItem();
              }
              this.dataSection.itemsCount += 20;
              this.sections.update(2, this.dataSection);
            }
          })
        }
        // ...
      }
      .padding({
        top: this.statusBarHeight
      })
    }
  }
  ```

#### **Data Item Addition and Deletion**

When [WaterFlowSections](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowsections12) is used to group subelements in **WaterFlow**, if you need to delete data from **WaterFlow**, you need to delete the data from the data source, update the value of **itemsCount** in the corresponding section, and perform the **sections.**[update()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#update12) operation. The complete code is as follows:

```
import { hilog } from "@kit.PerformanceAnalysisKit";
import { SectionsWaterFlowDataSource } from "../model/SectionsWaterFlowDataSource";

const TAG: string = 'FlowItemRemovePage';

// ...
@Entry
@Component
struct FlowItemRemovePage {
  @State currentItem: number = -1;
  // ...
  removeItem(item: number): void {
    let index: number = this.dataSource.indexOf(item);
    this.dataSource.deleteItem(index);
    const sections: Array<SectionOptions> = this.sections.values();
    let newSection: SectionOptions;
    let tmpIndex: number = 0;
    let sectionIndex: number = 0;
    for (let i: number = 0; i < sections.length; i++) {
      tmpIndex += sections[i].itemsCount;
      if (index < tmpIndex) {
        sectionIndex = i;
        break;
      }
    }
    newSection = sections[sectionIndex];
    newSection.itemsCount -= 1;
    if (newSection.crossCount && newSection.crossCount > newSection.itemsCount) {
      newSection.crossCount = newSection.itemsCount;
    }
    this.sections.update(sectionIndex, newSection);
  }

  build() {
    Column({ space: 0 }) {
      Refresh({ refreshing: $$this.isRefreshing, builder: this.headerRefresh() }) {
        WaterFlow({ scroller: this.scroller, sections: this.sections }) {
          LazyForEach(this.dataSource, (item: number) => {
            FlowItem() {
              Stack() {
                Row() {
                  Button('Delete')
                    .fontColor(Color.Red)
                    .backgroundColor(Color.White)
                    .onClick(() => {
                      try {
                        this.getUIContext().animateTo({ duration: 300 }, () => {
                          this.removeItem(item);
                        });
                      } catch (err) {
                        hilog.error(0x0000, TAG, `animateTo get exception, error:${JSON.stringify(err)}.`);
                      }
                    })
                }
                .width('100%')
                .height('100%')
                .borderRadius(8)
                .justifyContent(FlexAlign.Center)
                .zIndex(1)
                .visibility(this.currentItem === item ? Visibility.Visible : Visibility.Hidden)
                .backgroundColor('#33000000')

                ReusableFlowItem({ item: item })
              }
            }
            .transition({ type: TransitionType.Delete, opacity: 0 })
            .priorityGesture(LongPressGesture()
              .onAction(() => {
                this.currentItem = item;
              }))
            .width('100%')
            .borderRadius(8)
            .backgroundColor(Color.Gray)
          }, (item: string) => item)
        }
        // ...
    }
  }
}
```

#### Waterfall Animations

#### Animation for Deletion Operations

In certain development scenarios, deleting items from a **WaterFlow** component may require accompanying animation effects. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/4mSp0dVzRXuWnaSqJd91-w/en-us_image_0000002800269040.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAF2F4C9329329302EB2E07FFF1DEABE93CB6987FD0D3EF348548B4E28EA6CE3)

To achieve the effect shown in the preceding figure, you can configure the [transition()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component) attribute of **FlowItem** and add transition parameters so that the transition animation is displayed when the component is inserted or deleted. In addition, you can add the [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation) animation effect for the deletion. The complete code is as follows:

```
import { hilog } from "@kit.PerformanceAnalysisKit";
import { CommonConstants } from "../common/constants/CommonConstants";
import { SectionsWaterFlowDataSource } from "../model/SectionsWaterFlowDataSource";

const TAG: string = 'FlowItemRemoveAnimationPage';

// ...
@Entry
@Component
struct FlowItemRemoveAnimationPage {
  // ...
  build() {
    Column({ space: 0 }) {
      Refresh({ refreshing: $$this.isRefreshing, builder: this.headerRefresh() }) {
        WaterFlow({ scroller: this.scroller, sections: this.sections }) {
          LazyForEach(this.dataSource, (item: number) => {
            FlowItem() {
              Stack() {
                Row() {
                  Button($r('app.string.delete'))
                    .fontColor(Color.Red)
                    .backgroundColor(Color.White)
                    .onClick(() => {
                      try {
                        this.getUIContext().animateTo({ duration: 300 }, () => {
                          this.removeItem(item);
                        });
                      } catch (err) {
                        hilog.error(0x0000, TAG, `animateTo get exception, error:${JSON.stringify(err)}.`);
                      }
                    })
                }
                // ...
              }
            }
            .transition({ type: TransitionType.Delete, opacity: 0 })
            .priorityGesture(LongPressGesture()
              .onAction(() => {
                this.currentItem = item;
              }))
            .width('100%')
            .borderRadius(8)
            .backgroundColor(Color.Gray)
          }, (item: string) => item)
        }
        // ...
      }
      // ...
    }
    .padding({
      top: this.statusBarHeight
    })
  }
}
```

#### Edge Fading Effect

In certain development scenarios, you may need to apply a fade-out effect at the edges of the waterfall.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/hJUI6dxISqW1pZj4nVMWfg/en-us_image_0000002800109102.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAE658D6F3EA5521CA4EE2C6D7D2183330DE3078F8943EDFB96DF60F16B56EF9)

This effect can be implemented using the [fadingEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#fadingedge14) of the **WaterFlow** component, and the **fadingEdgeLength** parameter can be used to set the edge fade length. For details about the code, see [Setting the Edge Fading Effect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#example-5-setting-the-edge-fading-effect).

#### Scenario Case

#### **Scenario Description**

This case integrates functionalities such as pull-to-refresh, preloading, deletion with sliding displacement animation, sticky headers during scrolling, and automatic playback, applied to both grouped hybrid layout scenarios and sticky header scenarios. Through the development of these two scenarios, you can gain a deeper understanding of how to use **WaterFlow** in practical apps.

#### **Key Technologies**

1. Grouped hybrid layout in the waterfall
  Create multiple **SectionOptions** instances with different width and height settings to achieve a grouped hybrid layout effect. For details, see [Waterfall Layout](#waterfall-layout).
2. Pull-to-refresh and pull-up-to-load-more
  The Refresh component and [onScrollIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#onscrollindex11) method are used to implement the pull-down refresh and pull-up to load more functions. For details, see [Waterfall Data Update](#waterfall-data-update).
3. FlowItem deletion via long press
  Display a delete button via long press. Item deletion requires not only deleting the item from the source data, but also updating **itemsCount** of the corresponding section to ensure synchronization between grouped data and the data source. For details, see [Waterfall Animations](#waterfall-animations).
4. Sticky header effect in the waterfall
  Use the [onWillScroll()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#onwillscroll12) method and **position** attribute of **WaterFlow** to set the maximum sliding offset to achieve the sliding effect. For details, see [Waterfall Layout](#waterfall-layout).
5. Automatic playback for **FlowItem**
  Use the [onVisibleAreaChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#onvisibleareachange) method to detect the display status of the component and control the playback or pause of the video in **FlowItem**. For details, see [Scrolling Operations in Waterfall Layout](#scrolling-operations-in-waterfall-layout).

#### **Implementation effect**

The following figure shows the final effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/tC1uHFa-QAqllFBjmOKt0w/en-us_image_0000002828548997.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B236DEA14F62208FE5267337B747305F631686F621F5F27B07979EF6BF0895E)

#### FAQs

#### **How to forcibly display multiple FlowItems in the upper left corner?**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/7qXe65-vS-KiWKHFEuBdeg/en-us_image_0000002828668925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F17C011CE403D2ACD8FCD4AD4A40AE78AC6955CCD903A00708FE62DD71FA7A9)

Add a **FlowItem** at the root node of **WaterFlow**, and place the elements to be displayed in the upper left corner inside this **FlowItem**.

```
import { CommonConstants } from '../common/constants/CommonConstants';
import { MyDataSource } from '../model/MyDataSource'

@Entry
@Component
struct ForceShowOnTopLeftPage {
  // ...
  build() {
    Column({ space: 0 }) {
      Row() {
        Text($r('app.string.force_left_show'))
          .width('100%')
          .fontSize(24)
          .fontWeight(FontWeight.Bold)
          .margin({ top: '18vp', left: '16vp', bottom: '16vp' })
      }

      WaterFlow() {
        FlowItem() {
          Column() {
            ForEach(this.data.getTopMastData(5), (item: number) => {
              Text(`Top Hello ${item}`).fontSize(22)
            })
          }
          .margin({
            top: 4,
            bottom: 4
          })
        }
        .width('100%')
        .alignSelf(ItemAlign.End)
        .backgroundColor(Color.White)
        .borderRadius(8)

        LazyForEach(this.data, (item: number, index: number) => {
          FlowItem() {
            Row() {
              Text(`Hello ${item}`).fontSize(20)
            }
          }
          .width('100%')
          .height(30 + Math.random() * 30)
          .backgroundColor(Color.White)
          .borderRadius(8)
        }, (item: number) => item.toString())
      }
      .cachedCount(5)
      .columnsTemplate('1fr 1fr')
      .backgroundColor('#efefef')
      .columnsGap(10)
      .rowsGap(5)
      .margin({
        left: '16vp',
        right: '16vp'
      })
    }
    .backgroundColor('#efefef')
    .padding({
      top: this.statusBarHeight
    })
  }
}
```

#### **How to implement the dual waterfall flow effect?**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/zwg21gV7Ra-i5ASYzL_4zg/en-us_image_0000002800269042.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B09A64B9CA3155C4A951A0A02AF9172DFA9765A5FDBFA762976A3F3DE3749D32)

This is implemented using the grouping capability (SectionOptions) of **WaterFlow**. Reserve space in the middle **FlowItem** to display the category information, and then continue filling the waterfall with data. The complete code is as follows:

```
import { CommonConstants } from '../common/constants/CommonConstants';
import { MyDataSource } from '../model/MyDataSource'

@Entry
@Component
struct MergeDoubleWaterFlowPage {
  // ...
  build() {
    Column({ space: 2 }) {
      Row() {
        Text($r('app.string.merge_double_waterflow'))
          .width('100%')
          .fontSize(24)
          .fontWeight(FontWeight.Bold)
          .margin({ top: '18vp', left: '16vp', bottom: '12vp' })
      }

      WaterFlow({ scroller: this.scroller, sections: this.sections }) {
        LazyForEach(this.data, (item: number) => {
          FlowItem() {
            if (item === 21) {
              Column() {
                Text($r('app.string.recommend_goods'))
                  .align(Alignment.Center)
                  .width('100%')
                  .margin({ left: 16, top: 24, bottom: 24 })
                  .fontSize(24)
                  .fontWeight(FontWeight.Bold)
              }
            } else {
              Column() {
                Text('N ' + item)
                  .fontSize(12)
                  .height('16vp')
                Image($rawfile(`sections/${item % 4}.jpg`))
                  .objectFit(ImageFit.Cover)
                  .width('100%')
                  .layoutWeight(1)
              }
            }
          }
          .width('100%')
        }, (item: number) => item.toString())
      }
      .cachedCount(10)
      .rowsGap(5)
      .backgroundColor('#efefef')
      .width('100%')
      .height('100%')
    }
    .padding({
      top: this.statusBarHeight
    })
    .backgroundColor('#efefef')
  }
}
```

#### **How do I dynamically change the number of columns in the waterfall layout with pinch-to-zoom gestures?**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/FvJhBdADSWGTwB9jYtLiyg/en-us_image_0000002800109104.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3150F2E82C744C417C838190F6A9B25D4F585E25B90E8A500BDA8D9041244DA)

Dynamically control the number of columns in the waterfall layout by listening for users' pinch gestures and adjusting based on the scaling ratio. The complete code is as follows:

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { image } from '@kit.ImageKit';
import { CommonConstants } from '../common/constants/CommonConstants';
import { MyDataSource } from '../model/MyDataSource'

const TAG: string = 'StickOnTopPage';

// ...
@Entry
@Component
struct ZoomChangeColumnPage {
  // ...
  @State itemScale: number = 1;
  @State imageScale: number = 1;
  @State itemOpacity: number = 1;
  @State gestureEnd: boolean = false;
  @State pixelMap: image.PixelMap | undefined = undefined;
  @State columns: number = 4;
  @StorageProp(CommonConstants.AS_KEY_STATUS_BAR_HEIGHT) statusBarHeight: number = 0;
  private pinchTime: number = 0;
  private columnChanged: boolean = false;
  private oldColumn: number = this.columns;

  // ...
  changeColumns(scale: number): void {
    this.oldColumn = this.columns;
    if (scale > (this.columns / (this.columns - 0.5))) {
      this.columns--;
      this.columnChanged = true;
    } else if (scale < 1 && this.columns < 4) {
      this.columns++;
      this.columnChanged = true;
    }
    this.columns = Math.min(4, Math.max(1, this.columns));
  }

  build() {
    Column({ space: 2 }) {
      // ...
      Stack() {
        Image(this.pixelMap)
          .width('100%')
          .height('100%')
          .scale({
            x: this.imageScale,
            y: this.imageScale,
            centerX: 0,
            centerY: 0
          })
        WaterFlow() {
          // ...
        }
        .id('waterflow')
        .columnsTemplate('1fr '.repeat(this.columns))
        .backgroundColor(0xFAEEE0)
        .width('100%')
        .height('100%')
        .layoutWeight(1)
        .opacity(this.itemOpacity)
        .scale({
          x: this.itemScale,
          y: this.itemScale,
          centerX: 0,
          centerY: 0
        })
        .priorityGesture(
          PinchGesture()
            .onActionStart((event: GestureEvent) => {
              this.gestureEnd = false;
              this.pinchTime = event.timestamp;
              this.columnChanged = false;
              this.getUIContext().getComponentSnapshot().get('waterflow', (error: Error, pixelMap: image.PixelMap) => {
                if (error) {
                  console.info('error: ' + error.message);
                  return;
                }
                this.pixelMap = pixelMap;
              })
            })
            .onActionUpdate((event: GestureEvent) => {
              if (event.timestamp - this.pinchTime < 10000000) {
                return;
              }
              this.pinchTime = event.timestamp;
              let maxScale: number = this.oldColumn / (this.oldColumn - 1);
              this.itemScale = event.scale > maxScale ? maxScale : event.scale;
              this.imageScale = event.scale > maxScale ? maxScale : event.scale;
              this.itemOpacity = (this.itemScale > 1) ? (this.itemScale - 1) : (1 - this.itemScale);
              this.itemOpacity *= 3;
              if (!this.columnChanged) {
                this.changeColumns(event.scale);
              }
              if (this.columnChanged) {
                this.itemScale = this.imageScale * this.columns / this.oldColumn;
                if (event.scale < 1) {
                  this.itemScale = this.itemScale > 1 ? this.itemScale : 1;
                } else {
                  this.itemScale = this.itemScale < 1 ? this.itemScale : 1;
                }
              }
            })
            .onActionEnd((event: GestureEvent) => {
              this.gestureEnd = true;
              try {
                this.getUIContext().animateTo({ duration: 300 }, () => {
                  this.itemScale = 1;
                  this.itemOpacity = 1;
                });
              } catch (err) {
                hilog.error(0x0000, TAG, `animateTo get exception, error:${JSON.stringify(err)}.`);
              }
              AppStorage.setOrCreate<number>('columnsCount', this.columns);
            })
        )
      }
      .width('100%')
      .height('100%')
    }
    .padding({
      top: this.statusBarHeight
    })
  }
}
```

#### Sample Code

- Implementing the WaterFlow Masonry Layout Function
