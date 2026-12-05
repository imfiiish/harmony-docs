---
title: "Optimizing Frame Loss for Long List Loading"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-best-practices-long-list
fileName: bpta-best-practices-long-list
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing UI Rendering Performance"
updated: "2026-11-23 13:53:11"
---
# Optimizing Frame Loss for Long List Loading

#### Overview

Lists are one of the popular scenarios in application development. They can organize information into easy-to-understand and easy-to-operate forms, facilitating users to search for and obtain required information. Lists in an application involve a news list, a shopping cart list, various rankings, and the like. As information data accumulates, especially in news, shopping, and chat applications, the number of list data records may reach tens of thousands. Optimizing the performance of long lists loaded with a large amount of data is very important. A correct and high-performance long list application can significantly shorten the list rendering time, improve the page scrolling frame rate, reduce the application memory usage, thereby greatly enhancing user experience.

You can use the ScrollComponents library to quickly implement high-performance and smooth scrolling for long lists. It provides optimization functions such as component reuse, composable child components reuse, lazy loading, and reuse pool sharing, and supports pre-creation and preloading, greatly reducing the performance optimization cost of developers. For details about the implementation and best practices, see [Implementing a Long List Based on ScrollComponents](https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-list-based-on-scrollcomponents).

This section describes five optimization methods for long list loading. They can optimize the list rendering time, page scrolling frame rate, and application memory usage, thereby improving performance and user experience.

- Lazy loading: Enables on-demand loading of list data, effectively resolving the problems of prolonged loading times and excessive resource consumption caused by simultaneous loading of extensive lists. This optimization significantly enhances page responsiveness.
- Caching list items: The length of list items outside the screen can be customized. Combined with lazy loading, data is preloaded to improve the list scrolling experience.
- Dynamic preloading: Adjusts the number of prefetched data items outside the screen dynamically based on the loading time of historical tasks. Combined with lazy loading, the prefetched data is updated in real time when the list is scrolled to improve the scrolling experience.
- Component reuse: Offers a cache resource pool for reusable component objects. By reusing cached component objects, it reduces the overhead of frequently creating and destroying, thus enhancing component rendering efficiency.
- Layout optimization: Utilizes flattened layout schemes, reduces UI nesting layers and the number of components, and avoids excessive drawing to improve page rendering efficiency.

The following describes an example of loading a long list on the first screen of [HMOS World](https://gitcode.com/harmonyos_samples/hmosworld). Five tests are conducted to quantify the performance gains achieved through list optimization, thereby demonstrating the feasibility of these methods. Based on industry-standard metrics and real-world user experience insights, the following key metric items are compared and analyzed in the tests:

- Time To Full Display (TTFD): indicates the time used by the application to generate a first frame with complete content, including content that is asynchronously loaded after the first frame. This topic measures the time taken to load a long list on the screen for the first time with different data volumes.
- Janky Frames: indicates the frame loss ratio in a time period. HarmonyOS requires that each frame be drawn within 11.1 ms (90 Hz refresh rate). If the page is not drawn within 11.1 ms, frame loss occurs. Users can only notice the loss of frames when the loss occurs continuously.
- Unique Set Size (USS): indicates the private memory occupied by a process. After a process is destroyed, the USS is returned to the system. If a memory leak occurs, the USS is the best observation data.

According to the test results, the performance metrics of **LazyForEach** are similar to those of **ForEach** when the list data volume is small (within 100 records) and the performance bottleneck is not caused by full data loading at a time. However, when the list contains 10,000 data records, the performance of **ForEach** deteriorates significantly, the scrolling is obviously lagging, and the app may even crash. **LazyForEach** reduces the time required for displaying the first screen, lowers the USS of the app, and increases the frame rate of page scrolling by using lazy loading, caching list item, and component reuse. The comparison result is as follows.

**Figure 1**Startup comparison between **ForEach** and **LazyForEach** in the case of 10,000 data records

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/6bHVXwNKQwWiB47hLgen4Q/en-us_image_0000002823964167.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=17106AD3D8C45D17A911486260E4C97BBB917663C4676DDBDE66F8D9C18B2FDF)

**Figure 2**Scrolling comparison between **ForEach** and **LazyForEach** in the case of 10,000 data records

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/lw-37zWbRkGPVz1LPTiMeg/en-us_image_0000002823964163.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=B68BACD45FEEED8242F59D9D53B2D64C55DB12E8E685B50A86DF09BF49DEEC74)

#### LazyForEach

#### Principles

The HarmonyOS application framework provides two methods for loading and rendering data of container components.

- Method 1: Rendering repeated content
  You can use [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) to obtain data from arrays and create components for each data item, which reduces code complexity.
  ```
   ForEach(
      arr: ESObject[],
      itemGenerator: (item: ESObject, index?: number) => void,
      keyGenerator?: (item: ESObject, index?: number) => string
    ){}
  ```
- Method 2: Loading lazy data
  You can use [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach) to iterate over provided data sources and create corresponding components during each iteration.
  ```
  interface IDataSource {
    totalCount(): number;
    getData(index: number): ESObject;
    registerDataChangeListener(listener: DataChangeListener): void;
    unregisterDataChangeListener(listener: DataChangeListener): void;
  }
  
  interface DataChangeListener {
    onDataReloaded(): void;
    onDataAdd(index: number): void;
    onDataMove(from: number, to: number): void;
    onDataDelete(index: number): void;
    onDataChange(index: number): void;
  }
  
    LazyForEach(
      dataSource: IDataSource,
      itemGenerator: (item: ESObject) => void,
      keyGenerator?: (item: ESObject) => string
    ): void{}
  ```

#### ForEach

The following lists the **ForEach** operation process:

1. Loads all data from the list data source.
2. Creates a component for each item of the list and mounts the components to the component tree. When traversing over the list elements, a **ListItem** component node is created for each element and mounted to the root node of the List component tree in sequence.
3. Renders the **ListItem** component in the viewport of the screen. When a previously invisible **ListItem** is scrolled into the viewport, it can be directly rendered because it has been loaded and mounted to the component tree.

The following figure shows the data loading, component tree mounting, and page rendering.

**Figure 3**Rendering process of **ForEach** 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/htOl98DUR3-bAhCBp0_dyw/en-us_image_0000002823964161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=3972D2DCCD610CB2532FD27D4A150EF6CA19B4A006698A43ABAAF76F4C1F62E6)

If the data volume in the list is small and full loading at a time does not become a performance bottleneck, you can directly use **ForEach**. However, when the data volume is large and the component structure is complex, ForEach may encounter performance bottlenecks. Understandably, when a list is large, it takes a long time to complete the aforementioned load-create-mount process, resulting in slow page loading. In addition, although components outside the viewport are not displayed, they still occupy space in the memory. The performance issue is aggravated when the system is heavily loaded. In extreme cases, the application may exit unexpectedly.

To solve the preceding issue, the HarmonyOS application framework provides the lazy loading mode.

#### LazyForEach

The principle and rendering process of **LazyForEach** are as follows:

1. **LazyForEach** loads data on demand based on the screen viewport.
2. Creates components based on the loaded data and mounts them to the component tree and constructs a short component tree. The number of **ListItem** component nodes created and mounted to the **List** component tree root node is subject to how many list item components can be displayed in the viewport.
3. Shows only those components that are in the viewport. To display components outside the viewport on the screen, you must load data, create components, mount them to the component tree, and render the components on the screen.

The following figure shows the data loading, component tree mounting, and page rendering.

**Figure 4**Rendering process of LazyForEach

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/I7CwhHoURaO8LHRxqxsJiw/en-us_image_0000002824004153.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1948A5CC223899AEFAEA04B2F3DC3883B874F2A4351CC236823813E22B7D393)

**LazyForEach** implements on-demand loading, which is applicable to scenarios where the list data volume is large and the **List** component is complex. It reduces the time consumed for loading data at a time when the page is started for the first time, lowering the memory peak. When scrolling through a long list, new content is loaded as the user scrolls. This increased calculation during scrolling can impact performance. Data can be loaded only when the scrolling stops or reaches a threshold, which reduces unnecessary calculations and requests. This improves performance and enhances user experience. In a scenario of implementing on-demand loading, a balance between performance and user experience needs to be comprehensively considered, and loading logic and rendering methods need to be properly optimized, to improve overall performance.

#### Application Scenarios and Rules

**Application Scenarios**

**ForEach** is used to load all data from the list data source at a time and mount all data to the component tree at a time. **LazyForEach** is used to load some data on demand and construct only a short component tree. Based on the two significant differences between data loading and component tree construction, you can decide whether to select **ForEach** or **LazyForEach**.

| Rendering API | Selection Principle |
| --- | --- |
| ForEach | The list contains a small number of data records, and full data loading at a time is not a performance bottleneck. Compared with **LazyForEach**, **ForEach** has much simpler code. |
| LazyForEach | The list contains a large number of data records, and a performance bottleneck occurs when all list data is loaded at a time to create and render pages. |

**Use Rules**

For details, see the [Recommendations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach#recommendations) on **ForEach** and [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach#constraints) on **LazyForEach**.

#### Scenario Case

To compare the performance of the **List** component using **ForEach** and **LazyForEach** in different data volumes, you can reconstruct the related code. First, use **ForEach** to iterate over the list. Then, use **LazyForEach** to optimize the list. The following two key code snippets are obtained:

- Case 1: Using ForEach to load a list
  ```
  @Entry
  @Component
  export struct ForEachListPage {
    UIContext = this.getUIContext()
    context = this.UIContext.getHostContext() as common.UIAbilityContext;
  
    // ...
  
    build() {
      Column() {
        Header()
        List({ space: Constants.SPACE_16 }) {
          ForEach(this.articleList, (item: LearningResource) => {
            ListItem() {
              Column({ space: Constants.SPACE_12 }) {
                ArticleCardView({
                  articleItem: item,
                  isLiked: this.isLiked(item.id),
                  isCollected: this.isCollected(item.id)
                })
              }
            }
          }, (item: LearningResource) => item.id)
        }
        .width(Constants.FULL_SCREEN)
        .height(Constants.FULL_SCREEN)
        .padding({ left: 10, right: 10 })
        .layoutWeight(1)
      }
      .backgroundColor($r('app.color.text_background'))
    }
  }
  ```
- Case 2: Using LazyForEach to load a list
  ```
  @Entry
  @Component
  export struct LazyForEachListPage {
    UIContext = this.getUIContext()
    context = this.UIContext.getHostContext() as common.UIAbilityContext;
  
    // ...
  
    build() {
      Column() {
        Header()
        List({ space: Constants.SPACE_16 }) {
          if (this.data !== null) {
            // Optimization method 1: Use LazyForEach.
            LazyForEach(this.data, (item: LearningResource) => {
              ListItem() {
                Column({ space: Constants.SPACE_12 }) {
                  // Optimization method 3: Reuse components.
                  ReusableArticleCardView({
                    articleItem: item,
                    isLiked: this.isLiked(item.id),
                    isCollected: this.isCollected(item.id)
                  })
                }
              }
              .reuseId('article')
            }, (item: LearningResource) => item.id)
          }
        }
        .width(Constants.FULL_SCREEN)
        .height(Constants.FULL_SCREEN)
        .padding({ left: 10, right: 10 })
        .layoutWeight(1)
        // ...
      }
      .backgroundColor($r('app.color.text_background'))
    }
  }
  ```

To use the **LazyForEach** data source, implement the IDataSource API. For details, see the DiscoverView.ets code in "HMOS World".

#### Performance Analysis

In the long list scenario, 10, 100, 1,000, and 10,000 data records are simulated locally. **ForEach** and **LazyForEach** are used to test the full display time, list mounting time, and USS when lazy loading is disabled and enabled. Moreover, the frame loss rate in the scrolling process is analyzed. The list mounting time refers to the total duration for creating a component and mounting data. Ultimately, the Profiler tool of DevEco Studio is used to check the preceding metrics. The obtained data is as follows:

| Comparison Metrics | 10 Data Records | 100 Data Records | 1,000 Data Records | 10,000 Data Records |
| --- | --- | --- | --- | --- |
| Full display time | 1s 741 ms | 1s 786 ms | 1s 942 ms | 5s 841 ms |
| List mounting time | 87 ms | 88 ms | 135 ms | 3s 291 ms |
| Exclusive memory (after the swiping is complete) | 38.2 MB | 48.7 MB | 83.7 MB | 560.1 MB |
| Frame loss rate | 0.0% | 3.8% | 4.5% | 58.2% |

| Comparison Metrics | 10 Data Records | 100 Data Records | 1,000 Data Records | 10,000 Data Records |
| --- | --- | --- | --- | --- |
| Full display time | 1s 544 ms | 1s572ms | 1s 652 ms | 1s 707 ms |
| List mounting time | 88 ms | 89 ms | 94 ms | 97 ms |
| Exclusive memory (after the swiping is complete) | 38.1 MB | 44.6 MB | 46.3 MB | 82.9 MB |
| Frame loss rate | 0.0% | 2.3% | 3.6% | 6.6% |

The preceding data is obtained from repeated tests using DevEco Studio 4.0.3.415 and SDK 4.0.10.9. The data may vary with the device type. The test data is used to reflect the performance optimization trend and is for reference only.

**Figure 5**Comparison between metrics for **ForEach** and **LazyForEach** in different data volume

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/cJ6jzL7zTpKPe2eAP5GVXw/en-us_image_0000002795404172.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BCDE744C871BDDA0866D7D2F34FA67D1CDB75C231B3EEC7833759BE4ABB5EFA)

The test data shows that:

1. When the number of data records is less than or equal to 100, the performance difference between ForEach and LazyForEach is not obvious, and the performance indicators of both are acceptable. The code logic of ForEach is simpler than that of LazyForEach. Therefore, ForEach is recommended in this scenario.
2. When the number of data records exceeds 1,000, especially 10,000, ForEach has significant deterioration in list rendering, app memory usage, and frame loss rate. The list lags significantly during scrolling, and the app may even crash.
3. LazyForEach slightly increases memory usage, but there is no significant impact on list rendering time or frame loss rate. The performance remains good.

#### Cache List Items

#### Principles

You are advised to use [Code Linter](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter) for code inspection, focusing specifically on the [@performance/hp-arkui-set-cache-count-for-lazyforeach-grid](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-set-cache-count-for-lazyforeach-grid) rule. If issues related to this rule are identified in the scan results, adjust your code by following the optimization suggestions provided in this section.

As mentioned above, you should avoid loading all list items at a time. Instead, load data as required. For example, if a page can display six data items at a time, and no data is cached in advance, a white block may appear when you quickly scroll to the bottom of the list. This is because the data requested last time is limited to the six records on the screen. If the scrolling speed is too fast, the data cannot be loaded in a timely manner, and white blocks appear. While pursuing high performance, you should avoid these issues which may affect user experience.

**cachedCount** can be used to specify the number of **LazyForEach** items to be cached. After **cachedCount** is set, in addition to the **ListItem** components displayed on the screen, a specified amount of list item data outside the viewport of the screen is pre-cached. In this way, when you scroll down again after the data of a screen is loaded, the data requested last time is loaded first. After the loading is complete, the data requested this time is loaded. After the **cachedCount** cache list items are added, the rendering process of **LazyForEach** is as follows:

1. Request *n*+**cachedCount** pieces of data, and display *n* pieces of data on the screen.
2. When scrolling the list, move the caching list items to the viewpoint of the screen. In this case, you can render only the components, which improves the display efficiency.
3. When the list keeps scrolling and the number of preloaded list items outside the viewport is less than the value of **cachedCount**, a list item loading event is triggered to continue to preload list items.
4. When the list is scrolled up and down alternately, cache the value of **cachedCount** data records in both directions of the list.
5. When not set explicitly, **cachedCount** defaults to the number of nodes currently visible on screen; the maximum default value is **16**.

The following figure shows the data loading, component tree mounting, and page rendering.

**Figure 6**Cache area and rendering process 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/PFLjs7gbT1-9RefMB-PXRQ/en-us_image_0000002795404190.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADE7C5A9436CF7000386CA598664F5B0F7963D1ACEEABA18E89078384B153BDB)

#### Application Scenarios and Rules

**Application Scenarios**

Cache list items are applicable to scenarios where data requests take a long time, such as when the scrolling list contains a large amount of data resources, such as short videos and HD images. Data is preloaded from the network and cached, which shortens the preparation time before rendering and improves the list response speed.

**Use Rules**

Cache list items are valid only when **LazyForEach** is used. **ForEach** renders all data at a time, so the cache list items do not need to be set.

#### Scenario Case

The key code after caching list items is added to **LazyForEach** is as follows:

```
@Entry
@Component
export struct LazyForEachListPage {
  UIContext = this.getUIContext()
  context = this.UIContext.getHostContext() as common.UIAbilityContext;

  // ...

  build() {
    Column() {
      Header()
      List({ space: Constants.SPACE_16 }) {
        if (this.data !== null) {
          // Optimization method 1: Use LazyForEach.
          LazyForEach(this.data, (item: LearningResource) => {
            ListItem() {
              Column({ space: Constants.SPACE_12 }) {
                // Optimization method 3: Reuse components.
                ReusableArticleCardView({
                  articleItem: item,
                  isLiked: this.isLiked(item.id),
                  isCollected: this.isCollected(item.id)
                })
              }
            }
            .reuseId('article')
          }, (item: LearningResource) => item.id)
        }
      }
      .width(Constants.FULL_SCREEN)
      .height(Constants.FULL_SCREEN)
      .padding({ left: 10, right: 10 })
      .layoutWeight(1)
      // Optimization method 2: Use cachedCount
      .cachedCount(3);
    }
    .backgroundColor($r('app.color.text_background'))
  }
}
```

#### Performance Analysis

In this case, six data records can be loaded on each screen of the long list. To test the impact of different cache quantities on the frame loss rate, set **cachedCount** to 1, 2, 3, 6, 12, 18, and 30 respectively. Based on the sample project, the test result shows that when the number of caching items is not set (the default value of **cachedCount** is **1**), the frame loss rate is 6.6%. The frame loss rate decreases as the number of caching items increases. When the value reaches **3**, that is, half of the number of items displayed on the screen, the minimum frame loss rate is 3.7%. If the number of caching items continues to increase, the frame loss rate does not decrease significantly. Excessive cache quantity may even affect the frame loss rate.

**Figure 7**Impact of **cachedCount** on the list swiping frame rate upon 10,000 data records

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/B7OTC9OEQ0GyBBP4cDYptA/en-us_image_0000002795564124.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=D440E7F5D199B532C7D00545E0D10CCC09C688FE31895D1AE48757E43D03A032)

In the cache settings, set **cachedCount** to n/2, where n indicates the number of list items displayed on one screen. In actual development scenarios, you should properly adjust the number of cached items. For example, if the list items need to display network data and the network data loading is slow, you can set **cachedCount** to a value greater than n/2 to improve the browsing efficiency and experience of the list information. If the list needs to load large images or videos that occupy a large amount of memory, you can set **cachedCount** to a value less than n/2 to reduce memory usage. Therefore, in actual scenarios, you need to continuously try and verify to find a proper cache count to balance user experience and memory usage.

The number of data records to be cached is for reference only. The appropriate number varies with the application settings. Therefore, you need to test the application to determine the specific number of data records to be cached.

#### Dynamic Preloading

#### Principles

As shown in the preceding text for **LazyForEach**, **cachedCount** can be set to specify the number of data records to be cached. This solves the issue that white blocks may occur when you scroll to the bottom of the list and then scroll quickly. If a large amount of online data is used, white blocks may still appear during scrolling in weak network and fast scrolling scenarios. Setting **cachedCount** to a large value can reduce the occurrence of white blocks during scrolling, but increases the first screen loading time. You should achieve high performance while ensuring user experience.

HarmonyOS provides the content **Prefetcher** capability to dynamically adapt to network status. Images or resources are downloaded in advance to ensure that they can be displayed when needed, reducing the occurrence of white blocks.

**LazyForEach** uses **Prefetcher** to prefetch and pre-render data. After **Prefetcher** is used, in addition to the **ListItem** component displayed on the screen, some list item data outside the viewpoint of the screen is pre-rendered and prefetched. In this way, when you swipe down the list, the pre-rendered component is displayed first, and the prefetch range is dynamically adjusted outside the viewpoint of the screen. The prefetch logic is implemented in the **BasicPrefetcher** class of **Prefetcher**. **BasicPrefetcher** supports the separation of prefetch and pre-rendering (such as decoding an image and adding the image to the component tree), adaptive adjustment of the prefetch range, and preferential loading of the viewpoint, and cancellation of unnecessary tasks (in the scenario of quickly scrolling the list, unnecessary tasks are intelligently canceled). The rendering process is as follows:

1. Request *n* pieces of data, and display *m* pieces of data on the screen.
2. When the list is scrolled and the caching list items enter the viewport from outside, the pre-rendering component is displayed. Pre-fetching outside the screen viewport is dynamically adjusted, which is more efficient than setting **cachedCount**.
3. When the list is scrolled, the list items outside the screen are updated in real time, and the prefetch data and pre-rendered data are updated synchronously.

**Figure 8**Dynamic preloading and rendering process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/-9-vq_KgSj6GrVGsbRlmeA/en-us_image_0000002795564122.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E3C96E173DD604DDA415143BE23EBA6FF3680C25C5F48345BA2B1A14EA34F34)

#### Application Scenarios

Dynamic preloading is applicable to scenarios where data requests take a long time, for example, when a list contains a large number of images. Use the prefetch method of IDataSourcePrefetching in the data source of **LazyForEach** to load and cache data from the network in advance. **BasicPrefetcher** improves the scrolling experience and CPU usage saving, which in turn improves the application response speed.

#### Scenario Case

Implement the **DataSourcePrefetching** class to implement the **prefetch()** and **cancel()** methods of the **IDataSourcePrefetching** API. The code is as follows:

```
import { SongInfoItem } from './song';
import { HashMap } from '@kit.ArkTS';
import { fileIo } from '@kit.CoreFileKit';
import { IDataSourcePrefetching } from '@kit.ArkUI';
import { rcp } from '@kit.RemoteCommunicationKit';
let PREFETCH_ENABLED: boolean = false;
const CANCEL_CODE: number = 1007900992;
const IMADE_UNAVAILABLE = $r('app.media.startIcon');
export default class DataSourcePrefetching implements IDataSourcePrefetching {
  private dataArray: Array<SongInfoItem>;
  private listeners: DataChangeListener[] = [];
  private readonly requestsInFlight: HashMap<number, rcp.Request> = new HashMap();
  private readonly session: rcp.Session = rcp.createSession();
  cache(ID:number,body: ESObject){}
  constructor(dataArray: Array<SongInfoItem>) {
    this.dataArray = dataArray;
  }
  totalCount(): number {
    throw new Error('Method not implemented.');
  }
  getData(index: number): ESObject {
    throw new Error('Method not implemented.');
  }
  registerDataChangeListener(listener: DataChangeListener): void {
    throw new Error('Method not implemented.');
  }
  unregisterDataChangeListener(listener: DataChangeListener): void {
    throw new Error('Method not implemented.');
  }
  async prefetch(index: number): Promise<void> {
    PREFETCH_ENABLED = true;
    if (this.requestsInFlight.hasKey(index)) {
      throw new Error('Already being prefetched')
    }
    const item = this.dataArray[index];
    if (item.cachedImage) {
      return;
    }
    // Data request
    const request = new rcp.Request(item.albumUrl, 'GET');
    // Cache the network request object, which is convenient for handling when the request needs to be cancelled.
    this.requestsInFlight.set(index, request);
    try {
      // Send an http request to get a response.
      const response = await this.session.fetch(request);
      if (response.statusCode !== 200 || !response.body) {
        throw new Error('Bad response');
      }
      // Storing the loaded data information into a cache file.
      item.cachedImage = await this.cache(item.songId, response.body);
      // Delete the specified element
      this.requestsInFlight.remove(index);
    } catch (err) {
      if (err.code !== CANCEL_CODE) {
        item.cachedImage = IMADE_UNAVAILABLE;
        // Remove abnormal network request tasks.
        this.requestsInFlight.remove(index);
      }
      throw err as Error;
    }
  }
  cancel(index: number) {
    if (this.requestsInFlight.hasKey(index)) {
      // Returns the specified element of a MAP object.
      const request = this.requestsInFlight.get(index);
      // Cancel data request
      this.session.cancel(request);
      // Remove the canceled network request object
      this.requestsInFlight.remove(index);
    }
  }
  // ...
}
```

On the app list screen, create the **DataSourcePrefetching** and [BasicPrefetcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-prefetcher#basicprefetcher) objects. **BasicPrefetcher** is the basic implementation of the [IPrefetcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-prefetcher#iprefetcher) API. It provides an intelligent data prefetching algorithm to determine which data items should be prefetched based on the real-time changes in the visible area on the screen and the changes in the prefetching duration. During the **onScrollIndex** callback of the **List** component, call the [visibleAreaChanged()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-prefetcher#visibleareachanged-1) method of **BasicPrefetcher** and pass in the start coordinates of the **List**'s viewport. When the visible area changes, the prefetching range is updated in real time.

```
import { Header } from './header'
import { SongInfoItem } from './song';
import DataSourcePrefetching from '../model/ArticleListData';
import { ObservedArray } from '../utils/ObservedArray';
import { ReusableArticleCardView } from '../components/ReusableArticleCardView';
import Constants from '../constants/Constants';
import { PageViewModel } from './song';
import { BasicPrefetcher } from '@kit.ArkUI';
@Entry
@Component
export struct LazyForEachListPage {
  @State collectedIds: ObservedArray<string> = ['1', '2', '3', '4', '5', '6'];
  @State likedIds: ObservedArray<string> = ['1', '2', '3', '4', '5', '6'];
  @State isListReachEnd: boolean = false;
  // Create a DataSourcePrefetching object, which is a data source with task prefetching and cancellation capabilities.
  private readonly dataSource :ESObject= new DataSourcePrefetching(PageViewModel.getItems());
  // Create a BasicPrefetcher object, which is realized by the default dynamic prefetching algorithm.
  private readonly prefetcher = new BasicPrefetcher(this.dataSource);

  build() {
    Column() {
      Header()
      List({ space: Constants.SPACE_16 }) {
        LazyForEach(this.dataSource, (item: SongInfoItem ) => {
          ListItem() {
            ReusableArticleCardView({ articleItem: item })
          }
          .reuseId('article')
        })
      }
      .cachedCount(5)
      .onScrollIndex((start: number, end: number) => {
        // List scrolling triggers visibleareachan, updates the prefetch range in real time, and triggers calling prefetch and cancel interfaces.
        this.prefetcher.visibleAreaChanged(start, end)
      })
      .width(Constants.FULL_SCREEN)
      .height(Constants.FULL_SCREEN)
      .padding({ left: 10, right: 10 })
      .layoutWeight(1)
    }
    .backgroundColor($r('app.color.text_background'))
  }
}
```

#### Performance Analysis

In this case, six data records can be loaded on each screen of the long list. The impact of different **cachedCount** values on application performance is tested, including the number of white blocks in the fast scrolling scenario, CPU overhead ratio, and first screen loading duration. Compare the scenarios where **cachedCount** is set to **5** and **40** respectively. The Profiler tool of DevEco Studio is used to check the preceding metrics. The obtained data is as follows.

**1. Comparison between swiping scenarios**

| **cachedCount = 5** | **cachedCount = 40** | **Dynamic Preloading** |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/aAUD411pT0mLHYaWrFV8Tw/en-us_image_0000002823964173.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=14E53B2817746429EF6E671400606880E92B4A7B3FC01BBF8119395890E44ED3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/6n7x5JvAT5OBUOB3Snvk_Q/en-us_image_0000002823964171.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7308FA6DF7FE43EBD82B891F27C8654224BFF79F21E956A20A86D9C2F4A2176) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/bNGgXDArSASR23S_75cfPg/en-us_image_0000002824004151.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=84D5CFE541EAA1C6F65035516C71F8BCF6847DDEADA5FD238105B49A6D088364) |

| Data Setting | First Screen Loading | Number of Swipers During Swiping |
| --- | --- | --- |
| cachedCount = 5 | Fast | Many white blocks during swiping |
| cachedCount = 40 | Slow | No or few white blocks during swiping |
| Dynamic preloading | Fast | No or few white blocks during swiping |

**2. CPU overhead comparison**

Use Profiler to analyze and obtain the related trace diagram. Trace the entire process of **APP_LIST_FLING** (the list scrolls from the start to the end) on the application side to observe the CPU usage of the application. (Note: The obtained performance data varies with the device features and application scenarios. The provided values are for reference only.)

**Figure 9**Trace diagram for CPU usage upon cachedCount = 5

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/J-UcTmFFSFSjxgZy4_adUQ/en-us_image_0000002823964177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAC8816976044FCBC2D2B8A29E12B19491452CAD186E90197DDF8F800159DB73)

If the value of **cachedCount** is **5**, the CPU usage is 3.96%.

**Figure 10**Trace diagram for CPU usage upon cachedCount = 40

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/ridoJOwvQm67Qm07Sg3uPw/en-us_image_0000002824004147.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=E12CDC6B0A4E553891AA4E3E36CF7779F263D3C69D05B63F4F44DDDA5AEBFF84)

If the value of **cachedCount** is **40**, the CPU usage is 5.04%.

**Figure 11**Trace diagram for CPU usage upon dynamic preloading

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/7a2pRkq5Rgi0SKdQEfw0Ng/en-us_image_0000002823964181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA6B23CBDA352947C13EE03DE3B4D4AE1F7333F2729A51FBE4D62E38121E9556)

The CPU usage is 4.12% upon dynamic preloading.

| Data Setting | CPU Usage |
| --- | --- |
| cachedCount = 5 | 3.96% |
| cachedCount = 40 | 5.04% |
| Dynamic preloading | 4.12% |

**3. Comparison between durations for loading the first screen**

Use Profiler to analyze the related trace graph. The trace process starts from the **Process Creating** tag (application process creation phase) and ends when all images on the first screen are loaded. In this way, you can view the duration for loading the first screen of the application. Note that the performance data varies depending on the device and application scenario. The provided values are for reference only.

**Figure 12**Trace diagram of the duration for loading the first screen when **cachedCount** is set to **5**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/FiDWJ45QThW94449-oyMSQ/en-us_image_0000002795404170.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0D2CE05D26146D89C763E7840CB7B784A12E5845486633C4B36CE7321A97C97)

When **cachedCount** is set to **5**, the first-screen loading duration is 530.4 ms.

**Figure 13**Trace diagram of the duration for loading the first screen when **cachedCount** is set to **40**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/fiwPZnbhTM2C6dzI2LIg1A/en-us_image_0000002824004157.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEC41D336B840374DE30699CB00A879EFF917078EDA22CAAA8B3E5AB8DDCF541)

When **cachedCount** is set to **40**, the first-screen loading duration is 1.8s.

**Figure 14**Trace graph of the duration for loading the first screen upon dynamic preloading

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/RuP4fzcZQ-mXl_LpsdHivg/en-us_image_0000002823964175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=87B52BA21E0ED35BF4257869762DE907DBD81B3928C3D7AF7E7BE4D31B8A5EE1)

In the case of dynamic preloading, the first-screen loading duration is 545.5 ms.

| Data Setting | First-Screen Loading Duration |
| --- | --- |
| cachedCount = 5 | 530.4 ms |
| cachedCount = 40 | 1.8s |
| Dynamic preloading | 545.5 ms |

The experimental data shows that:

(1) When **cachedCount** is set to **5**, the first screen loading duration is short. While during scrolling, many white blocks appear and the CPU usage is low.

(2) When **cachedCount** is set to **40**, the first screen loading duration is 1.8 seconds. During scrolling, no white block occurs, and the CPU usage is high.

(3) If dynamic preloading is configured when **cachedCount** is set to **5**, the first screen loading duration is short. During scrolling, no white block occurs and the CPU usage is low.

**When LazyForEach loads large resources (such as images) online, use the dynamic preloading policy to avoid white blocks in weak network environments or during fast scrolling.**

The test data is subject to the sample program. The obtained performance data varies with the device features and application scenarios. The provided values are for reference only.

#### Reusing Components

#### Principles

HarmonyOS app framework supports component reuse. When a reusable component is removed from a component tree, it enters a recycling buffer. When a new component node is created, the system preferentially uses the node in the buffer to reduce the time for recreating the component. Especially in list scenarios, the custom child components have the same layout structure. When the list is updated, only state variables are different. Component reuse can improve the loading and response speed of the list page.

The component reuse mechanism is as follows:

1. When a component marked with **@Reusable** is detached from the component tree, the component and its corresponding **JSView** object are stored in the reuse cache.
2. When a new **ListItem** is to be displayed and a node needs to be created in the List component tree, system searches for the reusable component node from the reuse cache.
3. After finding and updating the reusable node, the system adds it to the component tree to reduce the time for creating component nodes and **JSView** objects.

**Figure 15**Principles for component reuse

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/QCdNAv5cQIGaY2VHo2Snvw/en-us_image_0000002795404174.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1045F3D093AB062F29500F979F77EFF2E56BF71AEAEA68F25B5946D7B74E08E1)

To validate the component reuse method, ensure that the following conditions are met:

- The custom component to reuse is decorated by the @Reusable decorator.
- The reusable custom child component created under a custom parent component will be added to the reusable node cache of the parent after being detached from the component tree.
- When a reusable child component is to be created under a custom parent component, the child component can be quickly created by updating the reusable component of the corresponding type, if any, in the reusable node cache of the parent component.
- ForEach loads all data at a time. Therefore, component reuse is not supported.

Common expressions

1. @Reusable indicates that the component can be reused. It is used together with LazyForEach lazy load to solve the bottleneck problem in the list scrolling scenario and improve the scrolling frame rate.
2. CustomNode is a custom virtual node that can be used to cache some content in the list, which improves performance and reduces unnecessary rendering. By using CustomNode, you can render only the data items in the current viewpoint and cache the data items that are not displayed. This reduces the number of rendered data items and improves performance.
3. RecycleManager is a recycling manager used to improve resource utilization. When a data item is scrolled out of the screen, the corresponding view object is not destroyed immediately. Instead, it is placed in the reuse pool. When a new data item needs to be displayed on the screen, RecycleManager obtains an existing view object from the reuse pool and binds the new data to the view to avoid frequent creation and destruction. RecycleManager reduces the number of times that views are created and destroyed, and improves the list scrolling smoothness and performance.
4. CachedRecycleNodes is a set of CustomNode objects, which are used to store recycled CustomNode objects for reuse.

#### Application Scenarios and Rules

**Application Scenarios**

If the UI thread frame rate bottleneck exists in the following service implementation, reuse the component:

- List scrolling (as shown in this example): When an application displays a large list of data, users' scrolling operation may cause frequent creation and destruction of list item views, leading to frame freezing and performance issues. The reuse mechanism of the List component can reuse the created list view to improve the scrolling smoothness.
- Dynamic layout update: If the layout of an application UI needs to be frequently updated based on user operations or data changes, repeatedly creating and destroying views may cause frequent layout calculation, affecting the frame rate. Component reuse can avoid unnecessary view creation and layout calculation, improving performance.
- Map rendering: In map rendering, frequently creating and destroying the data view may cause performance problems. Component reuse allows you to reuse created views and update only data, reducing view creation and destruction and improving performance.

To avoid the frame rate bottleneck of the UI thread, reuse components to improve application performance and user experience. Component reuse can reduce unnecessary view creation and destruction, reduce layout calculation and drawing operations, improving UI smoothness and response speed.

**Use Rules**

The rules for reusing components are as follows:

- Use the @Reusable identifier: The @Reusable identifier indicates that a custom component can be reused. It can be added to any custom component. Developers need to be careful when creating and updating custom components to ensure that the custom components can display correct behaviors after being reused.
- Cache and reuse scope: Reusable custom components can only be cached and reused within the same parent component. Instances of the same custom node cannot be reused under different parent components. For example, component A is a reusable component and is also a subcomponent of component B. Component A is cached in the reusable node of component B. However, when component A is created in component C, the cached component A of component B cannot be used.
- The component structure remains unchanged. The performance improvement brought by custom component reuse is mainly reflected in the reduction of the time for creating JS objects and the reuse of the component tree structure. If developers use rendering control syntax to greatly change the component tree structure of a custom component before and after reuse, the performance advantage of component reuse cannot be obtained.
- Component reuse is triggered only in specific scenarios. Component reuse occurs when a reusable component is removed from the component tree and added again. If the preceding scenarios do not exist, component reuse cannot be triggered. For example, if ForEach rendering control syntax is used to create a custom component, component reuse cannot be triggered due to the full expansion property of ForEach.

Component reuse can save creation time and optimize application performance. You need to process the creation and update of custom components, and limit the reuse scope and specific triggering scenarios to implement the reuse effect.

#### Scenario Case

The following code snippet supplements the code for component reuse based on the caching list items. To reuse a component, add the **@Reusable** annotation to the reused component and implement the **aboutToReuse** method. The key code is as follows:

```
@Component
@Reusable
export struct ReusableArticleCardView {
  @Prop articleItem: LearningResource = new LearningResource();
  @Prop isCollected: boolean = false;
  @Prop isLiked: boolean = false;
  onCollected?: () => void;
  onLiked?: () => void;

  aboutToReuse(params: Record<string, Object>): void {
    this.onCollected = params.onCollected as () => void;
    this.onLiked = params.onLiked as () => void;
  }
  build() {
    // ...
}
```

You do not need to assign values to the variables modified by **@Prop** because these variables are transferred from the parent component to the child component. If these variables are re-assigned in a child component, the content of the reused component triggers state update again, which deteriorates the component reuse performance. Instead, you only need to re-assign values to the **onCollected** and **onLiked** functions in the **aboutToReuse** method.

Set the **reuseId** of the reusable component. The key code is as follows:

```
@Entry
@Component
export struct LazyForEachListPage {
  UIContext = this.getUIContext()
  context = this.UIContext.getHostContext() as common.UIAbilityContext;

  // ...

  build() {
    Column() {
      Header()
      List({ space: Constants.SPACE_16 }) {
        if (this.data !== null) {
          // Optimization method 1: Use LazyForEach.
          LazyForEach(this.data, (item: LearningResource) => {
            ListItem() {
              Column({ space: Constants.SPACE_12 }) {
                // Optimization method 3: Reuse components.
                ReusableArticleCardView({
                  articleItem: item,
                  isLiked: this.isLiked(item.id),
                  isCollected: this.isCollected(item.id)
                })
              }
            }
            .reuseId('article')
          }, (item: LearningResource) => item.id)
        }
      }
      .width(Constants.FULL_SCREEN)
      .height(Constants.FULL_SCREEN)
      .padding({ left: 10, right: 10 })
      .layoutWeight(1)
      // Optimization method 2: Use cachedCount
      .cachedCount(3);
    }
    .backgroundColor($r('app.color.text_background'))
  }
}
```

If the reused component contains the **@Builder** custom build function, you are advised to use the [By-Reference Parameter Passing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#by-reference-parameter-passing) mode for state variables. By default, the function decorated by **@Builder** is transferred by value. When the transferred parameter is a state variable, the change of the state variable does not cause the UI in the **@Builder** method to be refreshed.

#### Performance Analysis

**Before Reusing Components**

As shown in the preceding text, **ForEach** has been reconstructed to **LazyForEach**, and the cache item (cachedCount = 3) is added. When you swipe the list at a constant speed, frame loss occurs at an interval of five frames, and this problem occurs regularly and repeatedly, as shown in the following figure.

**Figure 16**Components are not reused (even frame loss)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Y9J3FvTYRwmdN471LmW_TA/en-us_image_0000002795404182.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB61B36553B66804EF6A4DAC0AD048041F4D603F1C9D0F16952200F4C35D7C74)

As shown in the preceding figure, red and green areas appear alternately in the lane. The red area indicates frame loss, and the green area indicates normal frames. Analyze the time consumption in the red areas.

**Figure 17**Analysis of the duration for frame loss 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/W05MujHKR3OpDod5fNpJaA/en-us_image_0000002795564120.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=E95311C040FB94F9D36B9AE48A90AF7791467CF7A605D48A3F30DD148ED962F8)

**Figure 18**Amplified analysis of the frame loss part (total duration: 13.430 ms)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/jrJIYPO2TUSXX_rtT_wcKA/en-us_image_0000002824004159.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F3B3C7A5AC49685465D0B64AB0945A712A970702C72C209F9559FB950DF3C49)

Frame loss occurs in the red area in the preceding figure. When the top **ListItem** in the buffer is rendered, the BuildLazyItem operation takes 10.277 ms. As a result, the total time consumed by this frame is 13.430 ms, which exceeds 11.1 ms and frame loss occurs.

**After Reusing Components**

Modify the code, add the **@Reusable** annotation to the reused component **ArticleCardView**, enable the code related to component reuse, and swipe the list at the same speed. The detection result for the application frame rate is as follows:

**Figure 19**After reusing components (no frame loss)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/eQ4FRegATPOAr7rS6o6Q0w/en-us_image_0000002824004163.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8784DAD979D717DFB6CBA6D519E46E8D241F8229C20300BBE96E2DA2FFB745C9)

In the preceding figure, the list is quickly scrolled for 15.8s. If all lanes are green, no frame loss occurs and the frame loss rate is 0%. Zoom in on a frame, as shown in the following figure.

**Figure 20**Time consumption analysis of a frame after reusing components

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/Qsh2AmaXTxG-Ths7Z1RYgw/en-us_image_0000002824004165.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBA3A710636C250425D312E23BD49051379B91A13A4438772376E1C62CB0B7D3)

The duration taken by BuildLazyItem is 0.749 ms, which is far less than 10.277 ms before reusing. The following table lists the time consumption data before and after reusing.

| Reusing Components | Before | After |
| --- | --- | --- |
| Frame loss rate | 3.7% | 0% |
| Duration for BuildLazyItem | 10.277 ms | 0.749 ms |
| Duration for BuildRecycle | N/A | 0.221 ms |
| Total time | 13.430 ms | 7.310 ms |

As shown in Figure 19, the list is in green during the scrolling (in the 15.8s interval), the frame loss rate is 0%, and the regular and repeated frame loss in red shown in Figure 16 does not occur. This is because the component reuse function is enabled for the List. The time-consuming BuildLazyItem operation (which takes 10.277 ms) is not performed. When a new component node is created, the node in the cache is reused (which takes 0.97 ms), greatly reducing the time for recreating the component.

The preceding data is obtained from tests using DevEco Studio 4.0.3.415 and SDK 4.0.10.9. The data may vary with the device type. The test data is used to reflect the performance optimization trend and is for reference only.

#### Layout Optimization

#### Principles

List layout contains a large number of repeated ListItems. Therefore, optimizing the layout of each **ListItem** is very important. Incorrect layout causes excessive component trees and nesting layers. This increases high performance overhead during creation and layout drawing, resulting in UI freezing. Reducing the number of nested layers can improve the layout efficiency.

For the long list on the first screen in "HMOS World", you can change the linear layout of **ListItem** to the relative layout, reducing the maximum number of nesting layers from 5 to 2. During list rendering, this modification can significantly improve the page performance, especially when the data volume is large. Although this example is simple and the optimization space is limited, reducing the layout nesting layer and avoiding overdraw can significantly improve performance when the list elements are complex.

**Figure 21**Layer changes before and after layout optimization 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/-C4ZVqkSTcGfc-jUsGnr9A/en-us_image_0000002823964169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C33AB86BB6F61B25F7DC026C584EB01ECE85DA5CC9A1B6DE0DC3430AB167164)

#### Scenario Case

The code is reconstructed to compare the impact of layout nesting layers on the scrolling performance of List. The original code uses the linear layout, and the maximum number of nesting layers is 5. The code is optimized using the relative layout to reduce the maximum number of nesting layers to 2. In addition, the layout is deliberately over-nested, and the maximum number of nesting layers reaches 25. The sample code is as follows:

- Case 1: Linear layout, with a maximum of five nesting layers
  ```
  @Component
  export struct ArticleCardView {
    build() {
      Row() {                  // Linear layout, layer 1
        Column() {             // Linear layout, layer 2
          Column() {
            Text()
            Text()
          }
          Row() {              // Linear layout, layer 3
            Row(){             // Linear layout, layer 4
              Image('')          // Linear layout, layer 5
              Text()
            }
            Row(){
              Image('')
              Text()
            }
            Row(){
              Image('')
              Text()
            }
          }
        }
        Image('')
      }
    }
  }
  ```
- Case 2: Relative layout, with a maximum of two nesting layers
  ```
  @Component
  struct ArticleCardView {
    build() {
      RelativeContainer() {     // Relative layout, level 1
        Text()// ...
        Text()// ...
        Image('')// ...
        Text()// ...               // Relative layout, level 2
        Image('')// ...
        Text()// ...
        Image('')// ...
        Text()// ...
        Image('')// ...
      }
    }
  }
  ```
- Case 3: 20 layers nested deliberately, with a maximum number of 25 nesting layers
  ```
  @Component
  struct ArticleCardView {
    build() {
      Column() {
        Column() {
          Column() {
            // ...                  // Deliberate nesting with a maximum nesting level of 25 layers
          }.width('100%')
        }.width('100%')
      }.width('100%')
    }
  }
  ```

#### Performance Analysis

This case compares the USS, page scrolling frame rate, and frame loss rate of an application in normal and over-nested scenarios. Use ArkUI Inspector in DevEco Studio to view the page nesting layers, as shown in the following figure.

**Figure 22**Layout layers after extra nesting 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/po9Sm3dPRKmfNS8q2wTpKA/en-us_image_0000002795404176.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA95D586D0C25092A716BC6B759A604DE018F7A7E185E2AA070AEDA3A67C69EA)

After quickly scrolling 10,000 data records, you can obtain the impact of layout nesting layers on the list performance. The following figure shows the comparison.

| Layout | Relative Layout (Two Layers) | Linear Layout (Five Layers) | Extra Nested Linear Layout (25 Layers) |
| --- | --- | --- | --- |
| Exclusive memory | 78.4 MB | 80.1 MB | 153.7 MB |
| Frame loss rate | 0% | 0% | 2.3% |

Excessive layout nesting increases the application memory usage, affects the frame rate, and increases the frame loss rate. Therefore, developers need to optimize the layout when writing code for cyclic components such as lists. Generally, the maximum number of nesting layers of a layout should be 5 to 8. Over-optimizing the layout makes coding harder, decreases code readability, raises maintenance expenses, hinders multi-device compatibility, and does not greatly enhance performance.

#### Summary and Review

In the long list scenario, 10, 100, 1,000, and 10,000 data records are simulated locally. **ForEach** and **LazyForEach** are used to test the full display time, frame loss rate, and USS of the application when lazy loading is disabled and enabled. According to the test results, the performance metrics of **LazyForEach** are similar to those of **ForEach** when the list data volume is small (within 100 records) and the performance bottleneck is not caused by full data loading at a time. However, when the list contains a large amount of data, especially when there are 10,000 data records, the aforesaid four performance metrics of **ForEach** deteriorate exponentially, and obvious frame freezing or even application crash occurs when you scroll on the screen. **LazyForEach** uses the lazy loading technology to significantly reduce the time for displaying the first screen, reduce the exclusive memory of applications, and improve the page scrolling frame rate, bringing better performance. The following table lists the comparison metrics upon 10,000 data records.

| Performance Metrics | ForEach | LazyForEach | Cache List Item | After Reusing Components | After Layout Optimization |
| --- | --- | --- | --- | --- | --- |
| Full display time | 5s 841 ms | 1s 707 ms | 1s 658 ms | 1s 564 ms | 1s 339 ms |
| Frame loss rate | 58.2% | 6.6% | 3.7% | 0.0% | 0.0% |
| Exclusive memory | 560.1 MB | 82.9 MB | 81.7 MB | 80.1 MB | 78.4 MB |

The test results show that when **LazyForEach** is used, adding cache list items can improve the list scrolling frame rate by 2.9% and reduce the occurrence of white blocks during scrolling. By utilizing component reuse technology, there is no longer a need for frequent component creation. This leads to a significant decrease in regular and repeated frame loss, improves the loading and response speed of the list page, and reduces the frame loss rate by 3.7%. The test also proves that optimizing the page layout can significantly improve page performance when the data volume is large.

It should be noted that **ForEach**, **LazyForEach**, caching list items, component reuse, and layout optimization are subject to 10,000 data records that are simulated locally. The results of stress tests on **ForEach** and **LazyForEach** are obtained by using the method of control variables. Dynamic preloading is the conclusion drawn from data loading tests under weak network and fast scrolling. When discussing how **LazyForEach** loads and optimizes network data, dynamic preloading can be used. Dynamic preloading separates prefetching and pre-rendering, and updates list items, prefetched data, and pre-rendered data in real time during scrolling. This significantly reduces the white blocks that appear under weak network and fast scrolling.

The preceding data is obtained from tests using DevEco Studio 4.0.3.415 and SDK 4.0.10.9. The data may vary with the device type. The test data is for reference only and reflects only the performance optimization trend.

#### Sample Code

- Long List Using ForEach and LazyForEach
