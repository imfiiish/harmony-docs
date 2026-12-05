---
title: "ScrollComponents-based Waterfall Layout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-waterflow-based-on-scrollcomponents
fileName: bpta-waterflow-based-on-scrollcomponents
lang: en
section: "Best practices > UI development > Layout and Pop-up Windows"
updated: "2026-11-23 13:48:32"
---
# ScrollComponents-based Waterfall Layout

#### Overview

The waterfall layout is widely adopted in app development. It uses container layout rules to arrange elements from top to bottom, forming a multi-column UI where the content cascades down like a waterfall.

The waterfall layout is suitable for displaying various types of data such as images, shopping items, and live videos. When you swipe up and down in a waterfall layout, a large amount of data can be displayed with the infinite loading feature. However, elements of varying sizes lead to performance consumption during measurement and drawing. This topic describes how to develop a page in waterfall layout using the third-party library ScrollComponents for scenarios such as cross-page reuse, first-screen rendering acceleration, infinite scrolling, pull-down refresh, and pull-up loading.

ScrollComponents is designed to address issues of component reuse and implements high-performance scrolling through minimal code. With this library, you do not need to focus on recycled pool management or other performance optimization details. For details about how to install and use ScrollComponents, see [Quick Start](https://gitcode.com/openharmony-sig/scroll_components/blob/master/README.md#quick-start). ScrollComponents provides the following features:

- Smooth scrolling for pages in waterfall layout.
- Lazy loading, which eliminates the need for using LazyForEach and defining IDataSource, reducing code volume.
- Component reuse, which prevents frame drops during scrolling and improves scrolling performance.
- Recycled pool sharing, which enables component reuse across pages and parent components.
- Pre-creation, which reduces initial frame drops upon cold startup and improves scrolling performance.
- Preloading, which loads data in advance during scrolling to improve browsing experience.

Based on system capabilities such as [NodeAdapter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#nodeadapter12), [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode), [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode), [@ohos.arkui.Prefetcher (Prefetching)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-prefetcher), and [Class (FrameCallback)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-framecallback), ScrollComponents implements high-performance scrolling through efficient component reuse, frame-by-frame component pre-creation, dynamic content creation, and lazy loading. In addition, with the **WaterFlow** component created by **FrameNode**, ScrollComponents provides the **WaterFlowManager** API for waterfall page rendering and other capabilities of the **WaterFlow** component, simplifies the component usage and facilitates future capability expansion while meeting your normal development requirements.

#### How to Implement

#### Key Technologies

ScrollComponents encapsulates **NodeContainer** and **FrameNode** at the bottom layer, and implements capabilities such as lazy loading, component reuse, and component pre-creation using **NodeAdapter**, **BuilderNode**, and custom recycled pool. In addition, it provides the **WaterFlowManager** component and various system scrollable component capabilities to achieve high-performance scrolling effect. You only need to pass in a data source and **viewManager** to quickly implement lazy loading and component reuse, focusing more on service development.

Figure 1 shows the overall flowchart of **RecyclerView**. When a node is removed from the visible area, **NodeAdapter** notifies the view manager to recycle the component, which is processed by **NodeFactory** and eventually stored in the component recycled pool. When **NodeAdapter** notifies **viewManager** that a new node is required, **NodeFactory** requests a node from the recycled pool, updates and assembles the components, and returns the node. Finally, **NodeAdapter** adds the returned node to the visible area.

**Figure 1**Overall flowchart of RecyclerView 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/VwPbCi7HSWGUfIzi_x1qYQ/en-us_image_0000002795404388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=697ABFDD8575FD2D96FF2D3266BB3015CB234DE681581E751C61257066A6F96E)

#### How to Develop

1. Create a waterfall view manager.
  **WaterFlowManager** has only basic view capabilities. You need to customize a class that inherits from **WaterFlowManager** and implement the **onWillCreateItem()** method to obtain components from the recycled pool and enable the reuse capability. For details, see [Reusing Child Node Templates](#li18448145318540).
  In the created view manager instance, the **defaultNodeItem** attribute indicates the name of the default node template, and the **context** attribute indicates the UI context.
  ```
  import { type NodeItem, RecyclerView, WaterFlowManager } from '@hadss/scroll_components';
  
  class MyWaterFlowManager extends WaterFlowManager {
    onWillCreateItem(index: number, data: BlogData): NodeItem<Params> | null {
      // ...
    }
  }
  
  @Entry
  @Component
  struct StandardWaterFlowPage {
    waterFlowView: MyWaterFlowManager = new MyWaterFlowManager({
      defaultNodeItem: 'StandardGridImageContainer',
      context: this.getUIContext()
    });
  
    // ...
  }
  ```
  To quickly create a waterfall layout with **ScrollComponents** and improve scrolling efficiency through lazy loading and pre-creation, use **WaterFlowManager** provided by ScrollComponents without worrying out component reuse. For details, see [Quick Start](https://gitcode.com/openharmony-sig/scroll_components/blob/master/README.md#quick-start).
2. Initialize the WaterFlow component.
  During page initialization, call the **setViewStyle()** method of the view manager to set attributes for the **WaterFlow** component.
  ```
  this.waterFlowView.setViewStyle({ scroller: this.scroller })
    .height(CommonConstants.FULL_HEIGHT)
    .columnsTemplate(CommonConstants.WATER_FLOW_COLUMNS_TEMPLATE)
    .columnsGap(CommonConstants.COLUMNS_GAP)
    .rowsGap(CommonConstants.ROWS_GAP)
    .padding({
      top: CommonConstants.PADDING,
      left: CommonConstants.PADDING,
      right: CommonConstants.PADDING
    })
    .edgeEffect(EdgeEffect.Spring)
    .fadingEdge(true, { fadingEdgeLength: LengthMetrics.vp(80) });
  ```
3. Set the data source for the data-rendering component.
  1. Call the setDataSource() method of the view manager to set the data source. ScrollComponents supports lazy loading by default and provides APIs for adding, deleting, modifying, and querying data. You do not need to manage LazyForEach constraints or define a DataSource explicitly; just integrate and go. For details about the lazy loading APIs, see the description for providing the lazy loading capability for the view manager based on LazyNodeAdapter.
  2. Call the registerNodeItem method of the view manager to register the child node item template and pass in the template name and @Builder constructor.
  3. ScrollComponents provides the view placeholder component RecyclerView, which can render a waterfall list after being bound to a view container instance.
    ```
    import { type NodeItem, RecyclerView, WaterFlowManager } from '@hadss/scroll_components';
    
    @Entry
    @Component
    struct StandardWaterFlowPage {
      waterFlowView: MyWaterFlowManager = new MyWaterFlowManager({
        defaultNodeItem: 'StandardGridImageContainer',
        context: this.getUIContext()
      });
    
      // ...
      @State dataArray: BlogData[] = []; // Bind data source for data iteration
    
      /**
       * Disable the page transition animation when jumping from Index to this page.
       */
      pageTransition() {
        PageTransitionEnter({ duration: 0 });
        PageTransitionExit({ duration: 0 });
      }
    
      aboutToAppear(): void {
        // ...
        generateRandomBlogData().then((data: BlogData[]) => {
          this.waterFlowView.setDataSource(data);
          this.dataArray = data;
        }).catch((error: BusinessError) => {
          Logger.error('Failed to load blog data. Cause:' + JSON.stringify(error));
        });
        this.waterFlowView.registerNodeItem('StandardGridImageContainer', wrapBuilder(standardGridImageContainerBuilder));
        // ...
      }
    
      // ...
      build() {
        Column() {
          // ...
    
          RecyclerView({
            viewManager: this.waterFlowView
          });
    
        }
        .height(CommonConstants.FULL_HEIGHT)
        .backgroundColor($r('app.color.home_background_color'));
      }
    }
    
    // Define an item template
    @Builder
    function standardGridImageContainerBuilder($$: Params): void {
      GridImageView({ blogItem: $$.blogItem });
    }
    ```
  1. The @Builder function used in the **registerNodeItem()** method can only be defined globally.
  2. **this.waterFlowView.preCreate()** can be used to pre-create a component only after the node template is registered by calling the **registerNodeItem()** method.
4. Reuse a child node template.
  After customizing a template, you need to implement the
  onWillCreateItem()
  API when defining the waterfall view manager. In this API, you can obtain reusable nodes by calling
  dequeueReusableNodeByType()
  . You also need to update data in the
  aboutToReuse
  lifecycle of the reused component.
  1. List items with the same structure
    If the reused **FlowItem** components have the same structure, register the node template.
    ```
    class MyWaterFlowManager extends WaterFlowManager {
      onWillCreateItem(index: number, data: BlogData): NodeItem<Params> | null {
        let node: NodeItem<Params> | null = this.dequeueReusableNodeByType('StandardGridImageContainer');
        node?.setData({ blogItem: data });
        return node;
      }
    }
    
    @Entry
    @Component
    struct StandardWaterFlowPage {
      waterFlowView: MyWaterFlowManager = new MyWaterFlowManager({
        defaultNodeItem: 'StandardGridImageContainer',
        context: this.getUIContext()
      });
    
      // ...
    
      /**
       * Disable the page transition animation when jumping from Index to this page.
       */
      pageTransition() {
        PageTransitionEnter({ duration: 0 });
        PageTransitionExit({ duration: 0 });
      }
    
      aboutToAppear(): void {
        // ...
        this.waterFlowView.registerNodeItem('StandardGridImageContainer', wrapBuilder(standardGridImageContainerBuilder));
        // ...
      }
    
      // ...
    }
    
    // Define an item template
    @Builder
    function standardGridImageContainerBuilder($$: Params): void {
      GridImageView({ blogItem: $$.blogItem });
    }
    ```
  2. List items with composable child components
    If the reused **FlowItem** components have similar structures with slight variations, you need to define different @Builder functions to implement component reuse. For example, the components have identical headers and footers but different middle content like **Text** or **Image** components. In this case, **PartReuse** provided by **ScrollComponents** handle component reuse, with only one @Builder function defined. For details, see the [description about list items with composable child components for component reuse](https://gitcode.com/openharmony-sig/scroll_components/blob/master/README.md#splittable-child-components-within-list-items).
    When a component is to be destroyed, it is removed from the view container and enters the item recycled pool. When a component is to be created, the item node is obtained from the item recycled pool. If the item node is different from the target node, the component in **PartReuse** (the differential one) is recycled to the corresponding component recycled pool, combined with the item node to form the target component, and added to the view container.
    **Figure 2**Process of component reuse 
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/ve-rwVj-RsCqgC42G_g8Ug/en-us_image_0000002795564332.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=57755083D49F76D13D49BD521027E05DC043AA2F216BA60DC68F6C131BA95ABF)
    You can check whether the reuse is successful based on the log "generateItem reuse" in Figure 3.
    **Figure 3**Logs 
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/VhjZ_AyITymPDt-Rw8J_aA/en-us_image_0000002795404384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=03D7D3575673EE8853F6440DB8B1E871D40028A51504B3CEE5A166BD4CFE2CF5)
    Logs are disabled by default. To enable logs, set the **Config** parameter in the initialization method of **WaterFlowManager** and set **debug** to **true**.
    ```
    import { type NodeItem, PartReuse, RecyclerView, WaterFlowManager } from '@hadss/scroll_components';
    
    @Component
    struct BlogItem {
      @State blogItem: BlogData = new BlogData();
    
      // In reusable components, you must use aboutToReuse to update data, just like native recycling.
      public aboutToReuse(params: ESObject): void {
        this.blogItem = params.blogItem;
      }
    
      public aboutToRecycle(): void {
        this.blogItem.callback = undefined;
        this.blogItem.fetchUrl = ImageContent.EMPTY;
      }
    
      public build(): void {
        Column({ space: 12 }) {
          HeaderComponent({ blogItem: this.blogItem });
          if (this.blogItem?.content.length > 0) {
            // cache component.
            PartReuse({
              type: 'AdaptiveTextComponent',
              builder: wrapBuilder(AdaptiveTextComponentContainer),
              data: { blogItem: this.blogItem }
            });
          }
          if (this.blogItem?.images && this.blogItem.images.length > 0) {
            PartReuse({
              type: 'GridImageViewContainer',
              builder: wrapBuilder(gridImageViewContainerBuilder),
              data: { blogItem: this.blogItem }
            });
          }
    
          BottomContent({ blogItem: this.blogItem });
        }
        .padding(12)
        .backgroundColor(Color.White)
        .borderRadius(12);
      }
    }
    
    @Builder
    export function AdaptiveTextComponentContainer($$: Params): void {
      AdaptiveTextComponent({ blogItem: $$.blogItem });
    }
    
    @Builder
    function gridImageViewContainerBuilder($$: Params): void {
      GridImageView({ blogItem: $$.blogItem });
    }
    ```
  3. List items with different structures
    If the **FlowItem** structures differ significantly in terms of layout, number of differential components, and component types, you can define multiple reuse templates.
    ```
    class MyWaterFlowManager extends WaterFlowManager {
      onWillCreateItem(index: number, data: BlogData): NodeItem<Params> {
        let node: NodeItem<Params>;
        if (index % 2 === 0) {
          node = this.dequeueReusableNodeByType('ImageContainer');
        } else {
          node = this.dequeueReusableNodeByType('TextContainer');
        }
        node?.setData({ blogItem: data });
        return node;
      }
    }
    
    @Entry
    @Component
    struct MultiFlowItemPage {
      waterFlowView: MyWaterFlowManager = new MyWaterFlowManager({
        defaultNodeItem: 'ImageContainer',
        context: this.getUIContext()
      });
      scroller: Scroller = new Scroller();
      @State dataArray: BlogData[] = [];
      aboutToAppear(): void {
        this.initView();
        taskpool.execute(generateRandomBlogData).then((data: ESObject) => {
          this.dataArray = data;
          this.waterFlowView.setDataSource(data);
        }).catch((error: BusinessError) => {
          Logger.error('Failed to load blog data. Cause:' + JSON.stringify(error));
        });
    
        this.waterFlowView.registerNodeItem('ImageContainer', wrapBuilder(imageContainerBuilder));
        this.waterFlowView.registerNodeItem('TextContainer', wrapBuilder(textContainerBuilder));
    
        // ...
      }
    
      initView(): void {
        this.waterFlowView.setViewStyle({ scroller: this.scroller })
          // ...
      };
    
      build(): void {
        Column() {
          RecyclerView({
            viewManager: this.waterFlowView
          });
        }
        .height(CommonConstants.FULL_HEIGHT)
        .backgroundColor($r('app.color.home_background_color'));
      };
    }
    
    // Reusable Image Component Template.
    @Builder
    function imageContainerBuilder($$: Params) {
      ImageContainerView({ blogItem: $$.blogItem });
    }
    
    // Reusable Text Component Template.
    @Builder
    function textContainerBuilder($$: Params) {
      TextContainerView({ blogItem: $$.blogItem });
    }
    ```

#### Cross-Page Reuse of WaterFlow

#### When to Use

**WaterFlow** may be reused on multiple pages, for example, tabs. ScrollComponents allows you to reuse **WaterFlow** globally.

**Figure 4**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/_n1wznReQZm9ojk8pwFp_Q/en-us_image_0000002823964375.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=66070456C09525F56422D236F0ED03286F3A6A774063C3068BFFA43DD5061B36)

#### How to Develop

1. Define the recycled pool singleton.
  ScrollComponents generates a **RecycledPool** object by default. You can define a recycled pool singleton to store this object for cross-page use. The following singleton is for reference only. You can encapsulate it based on actual demands.
  ```
  import type { RecycledPool } from '@hadss/scroll_components';
  
  export class Utils {
    // ...
    private static utils_: Utils;
    public nodePool: RecycledPool | null = null;
    // ...
  }
  ```
2. Use the recycled pool singleton to save the RecycledPool object on the first waterfall page.
  **WaterFlowManager** provides the **getRecyclePool()** method to obtain the **RecyclePool** object and store it in the global singleton.
  ```
  if (Utils.getInstance().nodePool) {
    // Registration Reuse Pool
    this.waterFlowView.registerRecyclePool(Utils.getInstance().nodePool!);
  } else {
    Utils.getInstance().nodePool = this.waterFlowView.getRecyclePool();
  }
  ```
3. Share the RecyclePool object in the singleton across pages.
  Use the **registerRecyclePool()** method to register the **RecyclePool** object in the global singleton with the **WaterFlow** object defined on the page to implement recycled pool sharing of different **RecyclerView**s across pages.
  ```
  @Component
  export struct SharedPoolSecondPage {
    waterFlowView: MyWaterFlowManager = new MyWaterFlowManager({
      defaultNodeItem: 'TestBlogItemContainer',
      context: this.getUIContext()
    });
    // ...
  
    public aboutToAppear(): void {
      // ...
      if (Utils.getInstance().nodePool) {
        // Registration Reuse Pool.
        this.waterFlowView.registerRecyclePool(Utils.getInstance().nodePool!);
      } else {
        Utils.getInstance().nodePool = this.waterFlowView.getRecyclePool();
      };
      // ...
    };
  
    // ...
  };
  ```

#### Accelerated Rendering for the First Waterfall Page

#### When to Use

When users first access a waterfall page upon a cold start, a blank screen or white patches may be displayed due to numerous media resources such as images or videos, which can take a few seconds to load and gradually display content. ScrollComponents supports component pre-creation, so users can immediately see text and image outlines as soon as the page opens, minimizing lag.

**Figure 5**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/9N1ZWcaoSxeH6L77SnDigQ/en-us_image_0000002795564324.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B68BC6ECA8001BDC7A8B67FD174D30D42B4E39D2F397526699D49E5F42492FC)

#### How to Develop

Use the **preCreate()** method to pre-create the reuse template. The core code is as follows:

```
public aboutToAppear(): void {
  // ...
  // register components.
  this.waterFlowView.registerNodeItem('BlogItemContainer', wrapBuilder(blogItemContainerBuilder));
  this.waterFlowView.registerNodeItem('AdaptiveTextComponent', wrapBuilder(AdaptiveTextComponentContainer));
  this.waterFlowView.registerNodeItem('GridImageViewContainer', wrapBuilder(gridImageViewContainerBuilder));

  this.waterFlowView.preCreate('BlogItemContainer', 30);
  this.waterFlowView.preCreate('AdaptiveTextComponent', 30);
  this.waterFlowView.preCreate('GridImageViewContainer', 30);
  // ...
}
```

#### Performance Test

Load the same data to compare the completion latency results. Simulate the network request scenario a 1-second delay after the cold start.

@Reusable: During network requests, the main thread is idle for a long time. After the requests are complete, it takes a long time to draw frames for the first screen components.

**Figure 6**Test result of using @Reusable 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/rP7nN8UKRE2HQIBK9_W0mw/en-us_image_0000002824004355.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1F1062F0F230042D5CFED317A658828F461FC56FFD796E6CCBEFB181A6151BA)

ScrollComponents: During network requests, the main thread is idle for a short time. After the requests are complete, it takes a short time to draw frames for the first screen components.

**Figure 7**Test result of using ScrollComponents 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/cxbCJS2uROya_aRAeqzbhA/en-us_image_0000002824004363.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE921CE197D7362E3AB141E4FBA1C2C95AABDE021E48B13B535CBB4E572FC68D)

|  | Cold Start Latency | Main Thread Idle Duration | First Screen Component Creation Duration |
| --- | --- | --- | --- |
| ScrollComponents | 2.5s | 281 ms | 223 ms |
| @Reusable | 2.8s | 998ms | 467 ms |

As shown in the preceding table, ScrollComponents has a shorter completion latency (shortened by 300 ms) than the native @Reusable in the cold start scenario.

#### Infinite Scrolling of WaterFlow

#### When to Use

When a waterfall page contains numerous images or videos, white spaces (or blank areas) may occur when users swipe down quickly to the bottom of the list. This issue is particularly evident when users are accessing a lot of online content on a weak network and scrolling rapidly.

To minimize these white spaces caused by poor network during fast swiping, ScrollComponents provides the built-in Prefetcher, which supports dynamic adaptation to network conditions. This feature allows for resources like images to be loaded in advance, ensuring that they are ready for immediate display when needed, thereby reducing the occurrence of white spaces. Dynamic preloading is applicable to scenarios where data requests take a long time, such as when scrolling through a list filled with a large number of images.

**Figure 8**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/R5X_i5KASSGEw9vFChESQA/en-us_image_0000002823964369.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA84B1687E52E3B665905A44CA4BB35C10A7334364A1EDF585D3CD6BBA48B78C)

#### How to Develop

1. When creating a component instance, register the callbacks for the fetch and cancel operations with the view manager and set the data source.
  ```
  // Registers the callback that prefetcher invokes when a data referenced by a data source item needs to be fetched.
  this.waterFlowView.registerFetchCallback(this.fetchCallback);
  /**
   * Registers the callback that prefetcher invokes when a specific fetch should be
   * canceled to avoid wasting system resources, such as network bandwidth.
   */
  this.waterFlowView.registerCancelCallback(this.cancelCallback);
  taskpool.execute(generateRandomBlogData).then((data: ESObject) => {
    this.data = data;
    this.waterFlowView.setDataSource(data);
  }).catch((err: Error) => {
    const error = err as BusinessError;
    Logger.error(`generateRandomBlogData failed, code = ${error.code} message = ${error.message}`);
  });
  ```
2. Implement the fetchCallback() and cancelCallback() methods.
  ```
  fetchCallback: (item: ESObject, fetchId: number) => Promise<void> = (item: ESObject, fetchId: number) => {
    let data = item as BlogData;
    if (data.images.length === 0) {
      return Promise.resolve();
    }
    let url = data.images[0];
    if (this.imageCaches.has(url)) {
      // If cached, skip re-downloading and load the data directly.
      if (data.callback) {
        const cachedUrl = this.imageCaches.get(url);
        if (cachedUrl) {
          data.callback(cachedUrl);
        }
      } else {
        data.fetchUrl = this.imageCaches.get(url) as string;
      }
      return Promise.resolve();
    }
    this.fetches.set(fetchId, data);
    this.fetchAgent.postMessageWithSharedSendable({
      type: 'fetch',
      cachePath: this.cachePath,
      url: data.images[0],
      fetchId: fetchId
    });
    return Promise.resolve();
  };
  cancelCallback: (fetchId: number) => void = (fetchId: number) => {
    this.fetches.delete(fetchId);
    this.fetchAgent.postMessageWithSharedSendable({ type: 'cancel', fetchId: fetchId });
  };
  ```
3. Listen for changes to the scrollable child components.
  ```
  this.waterFlowView.setViewStyle({
    scroller: this.scroller
  })
    // ...
    .onScrollIndex((start: number, end: number) => {
      if (end > 0) {
        /**
         * Call this method when the visible area boundaries change.
         * The prefetcher will start prefetching after the first call to this method
         * in all cases where the autoStart option is not set to false.
         */
        this.waterFlowView.visibleAreaChanged(start, end);
      }
      // ...
    })
    .onVisibleAreaChange([0.0, 1.0], (isVisible: boolean) => {
      /**
       * By default, the prefetcher begins invoking user code to fetch data with the first call to
       * the visibleAreaChanged method.Sometimes, this can waste resources because, in practice,
       * onScrollIndex triggers the callback even when the component is not actually visible to the user.
       * To avoid this, subscribe to the onVisibleAreaChange event.
       */
      if (isVisible) {
        // Call this method to start prefetching.
        this.waterFlowView.nodeAdapter.prefetcher?.start();
      } else {
        // Call this method to stop prefetching. For instance,
        // this should be done if a related component becomes invisible.
        this.waterFlowView.nodeAdapter.prefetcher?.stop();
      }
    });
  ```
4. Modify the data structure.
  ```
  // Preload images using prefetch.
  Image(this.fetchUrl)
    .sourceSize({ width: 100, height: 100 })
    .width(CommonConstants.FULL_WIDTH)
    .aspectRatio(1)
    .objectFit(ImageFit.Cover);
  ```

#### Performance Test

Swipe the waterfall page containing the same data in a moderate and weak network condition respectively, and you can see the comparison of the occurrence of white spaces in the table below.

- Moderate network condition: The occurrence of white spaces decreases by 10% when the Prefetcher is used.
- Weak network condition: The occurrence of white spaces decreases by 17% when the Prefetcher is used.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | White Space Loading Duration | White Space Occurrence Rate | Decrease Rate |  |
| Native | Prefetcher |  |  |  |
| Moderate network condition | > 100 ms | 18.89% | 8.27% | 10.62% |
| > 40 ms | 19.23% | 8.47% | 10.76% |  |
| Weak network condition | > 100 ms | 55.38% | 38.03% | 17.35% |
| > 40 ms | 55.43% | 38.05% | 17.38% |  |

#### Pull-Down-to-Refresh in the Waterfall Layout

#### When to Use

Pull-down-to-refresh is a key function for improving user experience, which ensures seamless data loading and smooth interactions. You are advised to use lazy loading for data updates, preventing UI rendering from being blocked by media resource loading. For details about the implementation logic, see [Example 6: Implementing Pull-Down-to-Refresh and Pull-Up-to-Load-More](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#example-6-implementing-pull-down-to-refresh-and-pull-up-to-load-more).

**Figure 9**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/9yzg90f8SqWL23Th-wyZpg/en-us_image_0000002795404392.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F2107A162D71FB90166CFAB7DFAD59E0B1C5FCC64D96AD79E262E82D2F8FBAE)

#### How to Develop

You can use the **Refresh** component to wrap the waterfall page to implement the pull-down-to-refresh feature. Use the **onRefresh()** method to add data. The core code is as follows:

1. Define a listener to listen for data refresh and simulate data updates.
  ```
  generateRandomBlogData().then((data: BlogData[]) => {
    this.isRefreshing = false;
    this.data = data;
    this.waterFlowView.setDataSource(data);
  });
  ```
2. Bind the waterfall page to the Refresh component.
  ```
  this.waterFlowView.setViewStyle({ scroller: this.scroller })
    .edgeEffect(EdgeEffect.Spring)
    .width(CommonConstants.FULL_WIDTH)
    .height(CommonConstants.FULL_HEIGHT)
    .columnsTemplate(CommonConstants.WATER_FLOW_COLUMNS_TEMPLATE)
    .columnsGap(CommonConstants.COLUMNS_GAP)
    .rowsGap(CommonConstants.ROWS_GAP)
    .padding({
      top: CommonConstants.PADDING,
      left: CommonConstants.PADDING,
      right: CommonConstants.PADDING
    })
    .onReachEnd(() => {
      if (!this.isLoadMore) {
        this.isLoadMore = true;
        setTimeout(() => {
          generateRandomBlogData().then((data: ESObject) => {
            this.waterFlowView.nodeAdapter.pushData(data);
            this.isLoadMore = false;
          });
        }, 100);
      }
    });
  ```

#### Pull-Up-to-Load in the Waterfall Layout

When a waterfall page involves a large amount of data and requests for pagination, you can use lazy loading of ScrollComponents to implement the pull-up-to-load feature.

**Figure 10**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/LhDPjD5hSO2_8eu6ZBwYcA/en-us_image_0000002824004369.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=53BDBCD76BFAD590A00888D43308C4CD6FB36649CEB666085BAE0351D56E1C9C)

The core code is as follows:

```
this.waterFlowView.setViewStyle({ scroller: this.scroller })
  .edgeEffect(EdgeEffect.Spring)
  .width(CommonConstants.FULL_WIDTH)
  .height(CommonConstants.FULL_HEIGHT)
  .columnsTemplate(CommonConstants.WATER_FLOW_COLUMNS_TEMPLATE)
  .columnsGap(CommonConstants.COLUMNS_GAP)
  .rowsGap(CommonConstants.ROWS_GAP)
  .padding({
    top: CommonConstants.PADDING,
    left: CommonConstants.PADDING,
    right: CommonConstants.PADDING
  })
  .onReachEnd(() => {
    if (!this.isLoadMore) {
      this.isLoadMore = true;
      setTimeout(() => {
        generateRandomBlogData().then((data: ESObject) => {
          this.waterFlowView.nodeAdapter.pushData(data);
          this.isLoadMore = false;
        });
      }, 100);
    }
  });
```

Currently, [footer and footerContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowoptions) cannot be set when **FrameNode** creates **WaterFlow**.

#### Long-Press-to-Delete in the Waterfall Layout

When a user long presses an item, the delete button is displayed. The user can tap the button to delete the item.

**Figure 11**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/N27eE91fR5uDeq3d1XCfLQ/en-us_image_0000002824004371.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=12F30FAD47C68630751207603FB85F7773EE2EB6F07D8195F483C48895094458)

1. Bind the long-press gesture.
  ```
  Stack() {
    Image(this.blogItem.images[0])
      // ...
  }
  // ...
  .priorityGesture(
    GestureGroup(GestureMode.Exclusive,
      LongPressGesture().onAction(() => {
        this.showMenu = true;
      }))
  );
  ```
2. Delete the target data from the data source to delete the component.
  ```
    this.context.eventHub.on(CommonConstants.EVENT_REMOVE_ITEM, (blogItem: BlogData) => {
  
      let foundIndex =
        this.dataArray.findIndex((value: BlogData) => JSON.stringify(value) ===
        JSON.stringify(blogItem));
      if (foundIndex !== CommonConstants.NOT_FOUND_INDEX) {
        this.getUIContext().animateTo({ duration: 200 }, () => {
          this.waterFlowView.nodeAdapter.deleteData(foundIndex);
        });
      }
    });
  
  @Builder
  popUpBuilder(): void {
    Row({ space: 2 }) {
      Text($r('app.string.not_interested_button_text'));
    }
    .width(100)
    .height(50)
    .padding(5)
    .justifyContent(FlexAlign.Center)
    .onClick(() => {
      this.context.eventHub.emit(CommonConstants.EVENT_REMOVE_ITEM, this.blogItem);
      this.showMenu = false;
    });
  }
  ```

#### Mixed Section Layout on the Waterfall Page

#### When to Use

In the mixed section layout of the waterfall page, items vary based on areas. For example, the upper part displays one item per row, the middle part displays two items per row with consistent height, and the bottom part displays two items per row with different heights. For details about the mixed section layout, see [Mixed Section Layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-waterflow#mixed-section-layout).

**Figure 12**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/PuwFIZvdTtyzY6uqkSxIsA/en-us_image_0000002823964377.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AF2E43AF47C6ECBA755C1E79EEB2F25F8B203FFB499FDD3E2986E0C1BCC6FAF)

#### How to Develop

Create a **WaterFlowSections** object, bind different **FlowItem** configuration information to the object, and specify parameters such as number of items, number of rows and columns, and spacing. The parameters are customized based on **SectionOptions**. The sample code is as follows:

1. Set multiple SectionOptions.
  ```
  @State sections: WaterFlowSections = new WaterFlowSections();
  
  oneColumnSection: SectionOptions = {
    itemsCount: 3,
    crossCount: 1,
    columnsGap: 5,
    rowsGap: 10,
    margin: {
      top: 8,
      left: 0,
      bottom: 8,
      right: 0
    },
    onGetItemMainSizeByIndex: (index: number) => {
      if (index === 1) {
        return 100;
      } else {
        return 200;
      }
    }
  };
  twoColumnSection: SectionOptions = {
    itemsCount: 2,
    crossCount: 2,
    onGetItemMainSizeByIndex: () => {
      return 250;
    }
  };
  ```
2. Bind SectionOptions to a section during initialization and bind the section to WaterFlow.
  ```
  initView(): void {
    let sectionOptions: SectionOptions[] = [];
    let count = 0;
    let oneOrTwo = 0;
    while (count < this.dataCount) {
      if (oneOrTwo++ % 2 === 0) {
        sectionOptions.push(this.oneColumnSection);
        count += this.oneColumnSection.itemsCount;
      } else {
        sectionOptions.push(this.twoColumnSection);
        count += this.twoColumnSection.itemsCount;
      }
    }
    this.sections.splice(-1, 0, sectionOptions);
    this.waterFlowView.setViewStyle({ scroller: this.scroller, sections: this.sections })
      // ...
  
    // ...
  }
  ```
3. Update the section during page scrolling. After the section is updated, call the initialize method to update the WaterFlow component created by FrameNode. This way, the updated section takes effect.
  ```
  this.waterFlowView.setViewStyle({ scroller: this.scroller, sections: this.sections })
    // ...
    .onScrollIndex((_first: number, last: number) => {
      if (last + 20 >= this.waterFlowView.nodeAdapter.totalNodeCount) {
        let dataArray: number[] = [];
        for (let i = 0; i < 100; i++) {
          dataArray.push(i);
        }
        // update data when the page is scrolling.
        this.waterFlowView.nodeAdapter.pushData(dataArray);
        let newSection: SectionOptions = {
          itemsCount: 100,
          crossCount: 2,
          onGetItemMainSizeByIndex: () => {
            return 100;
          }
        };
        // update section
        this.sections.push(newSection);
        this.waterFlowView.setViewStyle({
          scroller: this.scroller, // it's very important to do initialize that makes section update.
          sections: this.sections,
        });
      }
    })
    // ...
  ```

#### Ceiling-Mounted Component in the Waterfall Layout

#### When to Use

When the horizontal list component is swiped up, it will be pinned to the top and the list below continues scrolling.

**Figure 13**Final effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/J-rYCUMWQBGzJjLW4khSOA/en-us_image_0000002795404380.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BF7BA64D248B6A5ECEBA8F468AE6F691E84057BD468307E3D9C236720726BA0)

#### How to Develop

Listen for the scroll event of the waterfall page and set the position for the ceiling-mounted component based on the offset after list scrolling. In this way, the component can scroll with the list and can be pinned to the top when it reaches the specified position.

1. Set SectionOptions.
  ```
  @State sections: WaterFlowSections = new WaterFlowSections();
  
  oneColumnSection: SectionOptions = {
    itemsCount: 3,
    crossCount: 1,
    columnsGap: 5,
    rowsGap: 10,
    margin: {
      top: 8,
      left: 0,
      bottom: 8,
      right: 0
    },
    onGetItemMainSizeByIndex: (index: number) => {
      if (index === 1) {
        return 100;
      } else {
        return 200;
      }
    }
  };
  twoColumnSection: SectionOptions = {
    itemsCount: 2,
    crossCount: 2,
    onGetItemMainSizeByIndex: () => {
      return 250;
    }
  };
  ```
2. Bind SectionOptions to a section during initialization and bind the section to WaterFlow.
  ```
  initView(): void {
    let sectionOptions: SectionOptions[] = [];
    let count = 0;
    let oneOrTwo = 0;
    while (count < this.dataCount) {
      if (oneOrTwo++ % 2 === 0) {
        sectionOptions.push(this.oneColumnSection);
        count += this.oneColumnSection.itemsCount;
      } else {
        sectionOptions.push(this.twoColumnSection);
        count += this.twoColumnSection.itemsCount;
      }
    }
    this.sections.splice(-1, 0, sectionOptions);
    this.waterFlowView.setViewStyle({ scroller: this.scroller, sections: this.sections })
      // ...
  
    // ...
  }
  ```
3. Add a ceiling-mounted component to the reserved position and render FlowItem to exclude the index of the ceiling-mounted component.
  ```
    this.waterFlowView.setViewStyle({ scroller: this.scroller, sections: this.sections })
      // ...
      .onWillScroll((offset: number) => {
        // Dynamically get the offset position of a waterfall flow
        this.scrollOffset = this.scroller.currentOffset().yOffset + offset;
      });
  
  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      RecyclerView({
        viewManager: this.waterFlowView
      });
      Stack() {
        // ...
      }
      .width(CommonConstants.FULL_WIDTH)
      .height(100)
      .padding({ left: CommonConstants.PADDING, right: CommonConstants.PADDING })
      .backgroundColor(Color.White)
      .hitTestBehavior(HitTestMode.Transparent)
      // Set the sticky component's offset.
      .position({ x: 0, y: this.scrollOffset >= 220 ? 0 : 220 - this.scrollOffset });
    }
    .backgroundColor($r('app.color.home_background_color'));
  }
  ```

#### Dynamic Column Switching in the Waterfall Layout

Dynamically adjusting the column count allows apps to switch between list and waterfall modes or adapt to screen width changes. **WaterFlow** inherits from **FrameNode**. Use [attribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#typedframenode12) of the node to modify that of **WaterFlow**. The sample code is as follows:

```
aboutToAppear(): void {
  let orientation = window.Orientation.AUTO_ROTATION;
  this.windowClass.setPreferredOrientation(orientation, (err: BusinessError) => {
    const errCode: number = err.code;
    if (errCode) {
      Logger.error('Failed to set window orientation. Cause:' + JSON.stringify(err));
      return;
    }
    Logger.info('Succeed to setting window orientation');
  });
  this.windowClass.on('windowSizeChange', (size) => {
    let viewWidth = size.width;
    let viewHeight = size.height;

    if (viewWidth > viewHeight) {
      this.waterFlowView.setViewStyle().columnsTemplate('1fr 1fr 1fr');
    } else {
      this.waterFlowView.setViewStyle().columnsTemplate('1fr 1fr');
    }
  });
  this.initView();
  // ...
}

initView(): void {
  this.waterFlowView.setViewStyle({ scroller: this.scroller })
    .height(CommonConstants.FULL_HEIGHT)
    .columnsTemplate(CommonConstants.WATER_FLOW_COLUMNS_TEMPLATE)
    .columnsGap(CommonConstants.COLUMNS_GAP)
    .rowsGap(CommonConstants.ROWS_GAP)
    .padding({
      top: CommonConstants.PADDING,
      left: CommonConstants.PADDING,
      right: CommonConstants.PADDING
    })
    .edgeEffect(EdgeEffect.Spring)
    .fadingEdge(true, { fadingEdgeLength: LengthMetrics.vp(80) });
}
```

#### Waterfall Animations

#### Fading Edge

[fadingEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#fadingedge14) is used to enable the fading edge effect for the **WaterFlow** component, and the **fadingEdgeLength** parameter is used to set the fading edge length. For details, see [Example 5: Setting the Edge Fading Effect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#example-5-setting-the-edge-fading-effect).

```
this.waterFlowView.setViewStyle({ scroller: this.scroller })
  .height(CommonConstants.FULL_HEIGHT)
  .columnsTemplate(CommonConstants.WATER_FLOW_COLUMNS_TEMPLATE)
  .columnsGap(CommonConstants.COLUMNS_GAP)
  .rowsGap(CommonConstants.ROWS_GAP)
  .padding({
    top: CommonConstants.PADDING,
    left: CommonConstants.PADDING,
    right: CommonConstants.PADDING
  })
  .edgeEffect(EdgeEffect.Spring)
  .fadingEdge(true, { fadingEdgeLength: LengthMetrics.vp(80) });
```

#### Animation for Deleting Components

Add [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto) when deleting a component to implement a smooth transition effect.

```
this.context.eventHub.on(CommonConstants.EVENT_REMOVE_ITEM, (blogItem: BlogData) => {

  let foundIndex =
    this.dataArray.findIndex((value: BlogData) => JSON.stringify(value) ===
    JSON.stringify(blogItem));
  if (foundIndex !== CommonConstants.NOT_FOUND_INDEX) {
    this.getUIContext().animateTo({ duration: 200 }, () => {
      this.waterFlowView.nodeAdapter.deleteData(foundIndex);
    });
  }
});
```

#### Sample Code

- ScrollComponents-based Waterfall Layout
