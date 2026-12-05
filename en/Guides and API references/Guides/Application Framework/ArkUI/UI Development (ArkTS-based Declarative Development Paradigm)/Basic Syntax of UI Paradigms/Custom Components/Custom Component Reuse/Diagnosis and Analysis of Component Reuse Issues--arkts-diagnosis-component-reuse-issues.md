---
title: "Diagnosis and Analysis of Component Reuse Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-diagnosis-component-reuse-issues
fileName: arkts-diagnosis-component-reuse-issues
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Custom Components > Custom Component Reuse"
updated: "2026-12-02 11:52:33"
---
# Diagnosis and Analysis of Component Reuse Issues

#### Overview

The essence of component reuse lies in a cache pool for custom components. For a custom component marked with the @Reusable decorator, it is instead placed into the cache pool when it enters the destruction process. When this custom component needs to be created, the system searches for a custom component with the corresponding reuse ID from the cache pool. If not found, it then proceeds to create a new instance. The cache pool for the @Reusable-marked custom component resides on its parent custom component. The pool and all cached instances within it are destroyed when the parent component is destroyed. For details about how to reuse custom components, see [Component Reuse](https://developer.huawei.com/consumer/en/doc/best-practices/bpta-component-reuse). In summary, the key concepts of component reuse are as follows:

- Cache pool: the pool located on the parent custom component for storing reusable custom component instances.
- @Reusable decorator: the decorator that marks a custom component to be moved into the cache pool when it is unmounted.
- reuseId: the key that serves as the identifier for a custom component within the cache pool, distinguishing between different component types.

Understanding these key concepts enables you to analyze and locate issues related to component reuse. This topic uses the list component as an example to introduce the analysis and resolution of common component reuse issues.

#### Analysis and Resolution of Component Reuse Issues Within a List

You can use AppAnalyzer to inspect component reuse issues in your app. After performing the predefined scenario and manual sliding inspections, AppAnalyzer generates a report for component reuse issues. This report presents the structural characteristics of list components and provides targeted optimization suggestions.

Follow these steps to inspect component reuse issues using AppAnalyzer:

1. Start AppAnalyzer in DevEco Studio.
2. The [positive and negative code examples](https://gitcode.com/harmonyos_samples/BestPracticeSnippets/tree/master/ComponentReuse) in this document are located in the positive and negative modules, respectively. You need to select the corresponding module during detection.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/KxaHankjSH2Mt4x2HNSdHw/en-us_image_0000002828668537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADEFECE9CD2C4CEF9F68BE957DEFDE271D858C9A65EF110E674ABB2AC2D86E0D)
3. Click **Manual performance page sliding inspection** and follow the prompts to perform the inspection.
4. By analyzing the inspection results and combining them with the number of creations for list items during the sliding process, you can determine that component reuse is not used or does not take effect for the current list.

The following sections describe several reuse scenario issues, providing code analysis and optimization suggestions to fix them.

#### Not Using Component Reuse

- **Scenario 1: The structure types of list items are the same.**
  All **ListItem** components share a single root component with a static layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/Cf090aE_RKmbdYGspqLvpg/en-us_image_0000002800268656.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=43BAD602EC506CAD06DED24D6A2EB4E018A207D4AAAAD61CD206D83EF52D660D)
  In the following example, **NewsContent** is the content component of a news list, which contains three child components: a **Text** component at the top, an **Image** component in the middle, and a **Text** component showing the publish time at the bottom.
  **Negative example**
  ```
  List() {
    LazyForEach(this.dataSource, (item: ItemData) => {
      ListItem() {
        NewsContent({ item: item })
        }
      }
    }, (item: ItemData) => item.id.toString())
  }
  ```
  ```
  @Component
  struct NewsContent {
    // ...
    @Builder
    myBuilder(item: ItemData) {
      TopView({ item: item })
      MiddleSingleImageView({ item: item })
      BottomView({ item: item })
    }
    build() {
      Column() {
        this.myBuilder(this.item)
      }
      // ...
    }
  }
  ```
  **Code analysis**
  The **ListItem** module employs a container-component structure and does not use **if-else** to implement conditional rendering of child components. The parent component **NewsContent** lacks a component reuse mechanism, resulting in the need to recreate an instance every time it is used. For complex components with time-consuming creation, this impacts scrolling performance and causes stuttering.
  **Optimization suggestion**
  In this scenario, since each item in the list is composed of the same type of elements and layout, the list item component can serve as the basic unit for reuse logic. Simply add the @Reusable decorator to the parent component **NewsContent**.
  **Positive example**
  ```
  @Reusable
  @Component
  struct NewsContent {
    // ...
  }
  ```
- **Scenario 2: list items with different structures**
  **(1) Container-component structure with variable child components**: The **ListItem** has only one root component, and the overall structure of this root component remains unchanged, but specific child components are swapped.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/HDMeO7adSS2dkKmrX0JPwg/en-us_image_0000002800108718.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A4D9E226857CB833AF66008ACED93C39E19DEF4C12904C070B81FF6D1119AC6)
  In the following example, **NewsContent** is the content component of the news list, which contains three child components: a **Text** component at the top, a component in the middle (displaying a single image, three images, or a video depending on the display type), and a **Text** component showing the publish time at the bottom.
  **Negative example**
  ```
  List() {
    LazyForEach(this.dataSource, (item: ItemData) => {
      ListItem() {
        NewsContent({ item: item })
      }
    }, (item: ItemData) => item.id.toString())
  }
  ```
  ```
  @Component
  struct NewsContent {
    // ...
    @Builder
    myBuilder(item: ItemData) {
      TopView({ item: item })
      if (item.type === 0) {
        MiddleSingleImageView({ item: item })
      } else if (item.type === 1) {
        MiddleThreeImageView({ item: item })
      } else {
        MiddleVideoView({ item: item })
      }
      BottomView({ item: item })
    }
    // ...
  }
  ```
  **Code analysis**
  The parent component **NewsContent** supports multiple list item types and uses **if-else** conditional rendering for different child components, including single-image, three-image, and video forms. Their layouts and constituent elements exhibit some differences.
  **Optimization Suggestion**
  Add the @Reusable decorator to the parent component NewsContent and configure [reuseId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-reuse-id#reuseid) based on the if-else branches. In the same custom component code, using **if/else** conditional statements to control the layout structure can lead to the creation of different components in different logical branches. This results in variations in the component tree structure. In such cases, you can use **reuseId** to distinguish between the changed branches. This ensures that the system can cache components with different layouts based on their **reuseId**, thereby improving reuse performance. For details, see [Using reuseId to Mark Components with Layout Changes](https://developer.huawei.com/consumer/en/doc/best-practices/bpta-component-reuse#section1239555818211). If there are too many if/else conditional branches, the reuseId classification will be too detailed. You can optimize the code by referring to [Overly Fine-Grained Classification of reuseId](#overly-fine-grained-classification-of-reuseid).
  **Positive example**
  ```
  List() {
    LazyForEach(this.dataSource, (item: ItemData) => {
      ListItem() {
        NewsContent({ item: item }).reuseId(`${item.type}`)
      }
    }, (item: ItemData) => item.id.toString())
  }
  ```
  ```
  @Reusable
  @Component
  struct NewsContent {
    // ...
  }
  ```
  **② Categorized combinatorial structure**: The **ListItem** module employs multiple distinct root component types, each with a unique layout composition.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/WDWoNrTaQXiI_s7EMpO5wA/en-us_image_0000002828548613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=8898276666C44E24E2188BA527C939848A25F7ED5D44EF99F9AD8F0CB38AC2F9)
  In the following example, the news list content page is implemented by **NewsContent**, which uses specific root components to display content with a single image, three images, or a video, depending on the display type.
  **Negative example**
  ```
  List() {
    LazyForEach(this.dataSource, (item: ItemData) => {
      ListItem() {
        if (item.type === 0) {
          SingleImageNewsContent({ item: item })
        } else if (item.type === 1) {
          ThreeImageNewsContent({ item: item })
        } else {
          VideoNewsContent({ item: item })
        }
      }
    }, (item: ItemData) => item.id.toString())
  }
  ```
  ```
  @Component
  struct SingleImageNewsContent {}
  
  @Component
  struct ThreeImageNewsContent{}
  
  @Component
  struct VideoNewsContent{}
  ```
  **Code analysis**
  The **if** conditional statement is used to render different custom components (**SingleImageNewsContent**, **ThreeImageNewsContent**, and **VideoNewsContent**) based on the item's type. None of these components are marked with the @Reusable decorator. In long lists, the absence of reuse forces the creation of component instances upon every rendering, which increases memory consumption, prolongs rendering, and causes UI stuttering.
  **Optimization Suggestion**
  While adding the @Reusable decorator to these custom components enables reuse, the approach remains suboptimal. Each reusable component encompasses multiple child elements (such as single-image, multiple-image, video, title, or timestamp child component), resulting in coarse-grained reuse. For performance improvement, refer to "Positive example 2" to achieve finer-grained reuse by independently encapsulating and reusing specific content modules.
  **Positive example 1**
  ```
  @Reusable
  @Component
  struct SingleImageNewsContent {
    // ...
  }
  
  @Reusable
  @Component
  struct ThreeImageNewsContent {
    // ...
  }
  
  @Reusable
  @Component
  struct VideoNewsContent {
    // ...
  }
  ```
  **Positive example 2**
  To reuse and update local content more flexibly, reduce the reuse granularity. That is, enable reuse for the child components inside the parent component that need to be reused, rather than reusing the parent component itself, to avoid full updates. This can significantly enhance the smoothness of list scrolling and reduce memory usage. For details, see [Scenario 3: list items with composable child components](#not-using-component-reuse).
- **Scenario 3: list items with composable child components**
  **ListItem** has no root component; instead, various child components are combined with each other to form multiple layouts.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/BV3C2PRHS3ePQ9UufyzNCA/en-us_image_0000002828668539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C84CBE8861C58FAE3C602C3020A4F11E40438CB8FC21F69A81E48CD6747172C)
  In the following example, the child components of **ListItem** include a **Text** component at the top, a component in the middle (displaying a single image, three images, or a video depending on the display type), and a **Text** component at the bottom.
  **Negative example**
  ```
  // ...
  @Builder
  itemBuilderVideo(item: ItemData) {
    Column() {
      TopView({ item: item })
      MiddleVideoView({ item: item })
      BottomView({ item: item })
    }
  }
  // ...
  List() {
    LazyForEach(this.dataSource, (item: ItemData) => {
      ListItem() {
        if (item.type === 0) {
          this.itemBuilderSingleImage(item)
        } else if (item.type === 1) {
          this.itemBuilderThreeImage(item)
        } else {
          this.itemBuilderVideo(item)
        }
      }
    }, (item: ItemData) => item.id.toString())
  }
  // ...
  ```
  ```
  @Component
  struct TopView {}
  
  @Component
  struct MiddleVideoView {}
  
  @Component
  struct BottomView {}
  ```
  **Code analysis**
  The conditional rendering of a **ListItem** is implemented by using an if-else statement within the @Builder function. The custom components used inside this builder—**TopView**, **MiddleVideoView**, and **BottomView**—are not decorated with @Reusable. In long lists, the absence of reuse forces the creation of component instances upon every rendering, which increases memory consumption, prolongs rendering, and causes UI stuttering.
  **Optimization Suggestion**
  Since the @Reusable decorator needs to be used with custom components, you can add the @Reusable decorator to the custom components inside @Builder. By encapsulating the different types of list items into independent custom components and applying @Reusable to them, finer-grained reuse can be achieved, thereby improving component reuse efficiency and overall rendering performance.
  **Positive example**
  ```
  @Reusable
  @Component
  struct TopView {
    // ...
  }
  
  @Reusable
  @Component
  struct BottomView {
    // ...
  }
  
  @Reusable
  @Component
  struct MiddleSingleImageView {
    // ...
  }
  
  @Reusable
  @Component
  struct MiddleThreeImageView {
    // ...
  }
  
  @Reusable
  @Component
  struct MiddleVideoView {
    // ...
  }
  ```

#### Incorrect Component Reuse

- **Scenario 1: reuse enabled in child components but not in parent**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/f3jEO1ndRRKtkB2cADYGVg/en-us_image_0000002800268658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=971212B748B539A1D54907C6223257F1B13831D57EA2987A94B484DD8E9F18B3)
  In the following example, **NewsContent** is the content component of a news list, which contains three child components: a **Text** component at the top, an **Image** component in the middle, and a **Text** component showing the publish time at the bottom.
  **Negative example**
  ```
  @Component
  struct NewsContent {
    // ...
    @Builder
    myBuilder(item: ItemData) {
      TopView({ item: item })
      MiddleSingleImageView({ item: item })
      BottomView({ item: item })
    }
  
    build() {
      Column() {
        this.myBuilder(this.item)
      }
    }
  }
  
  @Reusable
  @Component
  struct TopView {
    // ...
  }
  ```
  **Code analysis**
  The parent component NewsContent does not use component reuse, but the child components such as TopView use component reuse. When the parent component does not use component reuse but the child component uses component reuse, the reuse mechanism will fail. Because the parent component needs to be recreated when it disappears from the UI or is destroyed, its mounted child components and their corresponding cache pools are also destroyed, forcing the child components to be recreated as well, negating the purpose of reuse.
  **Optimization Suggestion**
  Raise the reuse level by enabling reuse for the parent component. Specifically, add the @Reusable decorator to **NewsContent** and disable reuse for its child components.
  **Positive example**
  The following is a simple example for reference. If different child components are rendered based on the if/else condition, for example, single image, three images, and video, you can optimize the code by referring to [Scenario 2: list items with different structures](#not-using-component-reuse) and [Scenario 3: list items with composable child components](#not-using-component-reuse) in [Not Using Component Reuse](#not-using-component-reuse).
  ```
  @Reusable
  @Component
  struct NewsContent {
    // ...
  }
  ```
- **Scenario 2: nested reuse**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/7ph8cBtJQBaxa-f9o8-F8g/en-us_image_0000002800108720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA6252A2B4C7ACAEDFE1A2241B0C9113A4419CAB497B9162765CE2DC8673E2E4)
  In the following example, **NewsContent** is the content component of a news list, which contains three child components: a **Text** component at the top, an **Image** component in the middle, and a **Text** component showing the publish time at the bottom.
  **Negative example**
  ```
  @Reusable
  @Component
  struct NewsContent {
    // ...
    @Builder
    myBuilder(item: ItemData) {
      TopView({ item: item })
      MiddleSingleImageView({ item: item })
      BottomView({ item: item })
    }
  
    build() {
      Column() {
        this.myBuilder(this.item)
      }
    }
  }
  
  @Reusable
  @Component
  struct TopView {
    // ...
  }
  
  // ...
  ```
  **Code analysis**
  Both the parent component (**NewsContent**) and its child components (such as **TopView**) have component reuse enabled, forming a "nested reuse" structure. In this mode, while each reusable component is encapsulated as an independent custom component and supports reuse as a whole, updates to a child component's content still trigger its independent reuse mechanism. Since the child components' reuse behavior is constrained by the reuse state of the outer component, it is difficult to fully leverage the advantages of reuse. When the content of different reusable component types varies significantly, frequent creation and destruction still occur, resulting in higher performance overhead and a marked reduction in reuse effectiveness.
  **Optimization Suggestion**
  With the parent component already enabling reuse, if child components have simple content, disable reuse for them and let the parent component control reuse holistically. Avoid "reuse within reuse" to prevent recreations caused by mismatched inner-layer reuse IDs.
  **Positive example**
  The following is a simple example for reference. If different child components are rendered based on the if/else condition, for example, single image, three images, and video, you can optimize the code by referring to [Scenario 2: list items with different structures](#not-using-component-reuse) and [Scenario 3: list items with composable child components](#not-using-component-reuse) in [Not Using Component Reuse](#not-using-component-reuse).
  ```
  @Component
  struct TopView {
    // ...
  }
  
  @Component
  struct BottomView {
    // ...
  }
  
  @Component
  struct MiddleSingleImageView {
    // ...
  }
  ```
- **Scenario 3: overly coarse classification of reuseId**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/1Y27UIUiSA-cWqKbUIJC8A/en-us_image_0000002828548615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=13B31EAA0E18B6CBDEB721FC7E057B203BE64533847A28266AACC4D720193DB7)
  In the following example, **NewsContent** is the content component of the news list, which contains three child components: a **Text** component at the top, a component in the middle (displaying a single image, three images, or a video depending on the display type), and a **Text** component showing the publish time at the bottom.
  **Negative example**
  ```
  List() {
    LazyForEach(this.dataSource, (item: ItemData) => {
      ListItem() {
        NewsContent({ item: item })
      }
    }, (item: ItemData) => item.id.toString())
  }
  ```
  ```
  @Reusable
  @Component
  struct NewsContent {
    // ...
    @Builder
    myBuilder(item: ItemData) {
      TopView({ item: item })
      if (item.type === 0) {
        MiddleSingleImageView({ item: item })
      } else if (item.type === 1) {
        MiddleThreeImageView({ item: item })
      } else {
        MiddleVideoView({ item: item })
      }
      BottomView({ item: item })
    }
    // ...
  }
  ```
  **Code analysis**
  When the parent component **NewsContent** has component reuse enabled, but no explicit **reuseId** is set, its reuse ID defaults to the component name **NewsContent**. Without distinct **reuseId** values for the different types in the **if-else** branches (single-image, three-image, and video forms), the reuse classification granularity is too coarse. When component instances with significant structural or content differences share this generic reuse ID, the reuse pool cannot distinguish between them accurately, leading to incorrect reuse or frequent recreations.
  **Optimization Suggestion**
  Based on the component's structure, layout, and characteristics, you should configure independent and stable reuse IDs for different types. By setting fine-grained, semantic reuse IDs, the reuse mechanism can truly exert its performance advantages while ensuring rendering correctness.
  **Positive example**
  ```
  List() {
    LazyForEach(this.dataSource, (item: ItemData) => {
      ListItem() {
        NewsContent({ item: item }).reuseId(`${item.type}`)
      }
    }, (item: ItemData) => item.id.toString())
  }
  ```

#### Overly Fine-Grained Classification of reuseId

The figure below briefly illustrates a common list effect: with three different types of list items in the display area. In real scenarios, there are more types—even up to dozens in complex ones. Strict classification by list item type in such cases leads to excessively fine-grained classification. As new types of list items continuously enter the viewport during scrolling, new instances of these types are created, which can easily cause scrolling stuttering.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/tl2XZm-UR066PvvfBSO_sg/en-us_image_0000002828668541.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=830E9223388C1D13CA0E8C805FBA7A011A43478B7CB8479AAD8F0CE67A1058C0)

In the following example, **NewsContent** is the content component of the news list, which contains various child components: a **Text** component at the top, a component in the middle (displaying text, a single image, three images, or a video depending on the display type), and a **Text** component showing the publish time at the bottom.

**Negative example**

```
List() {
  LazyForEach(this.dataSource, (item: ItemData) => {
    ListItem() {
      NewsContent({ item: item }).reuseId(`${item.type}`)
    }
  }, (item: ItemData) => item.id.toString())
}
```

```
@Reusable
@Component
struct NewsContent {
  // ...
  @Builder
  myBuilder(item: ItemData) {
    TopView({ item: item })
    if (item.type === 0) {
      MiddleTextView({ item: item })
    } else if (item.type === 1) {
      MiddleTextNoTitleView({ item: item })
    } else if (item.type === 2) {
      MiddleSingleImageView({ item: item })
    } else if (item.type === 3) {
      MiddleThreeImageView({ item: item })
    } else if (item.type === 4) {
      MiddleVideoView({ item: item })
    } else if (item.type === 5) {
      // ...
    } else {
      // ...
    }
    BottomView({ item: item })
  }
  // ...
}
```

**Code analysis**

Each list item with a distinct layout structure is assigned an independent **reuseId**, and each type of list item is implemented separately. During scrolling, the template hit rate is extremely low, which easily causes stuttering. When **reuseId** settings are overly fine-grained (for example, assigning a unique ID to each data item), the reuse cache pool is overly split into multiple small cache buckets, reducing the component reuse rate.

**Optimization Suggestion**

Merge list items with similar structures into the same type to improve the reuse hit rate. In the example above, the **MiddleTextView** and **MiddleTextNoTitleView** list items differ only in whether a title is present. Thus, consider merging them into the same template type (**MiddleTextView**) and use the **visibility** property to toggle the effect.

Common factors that allow template merging are as follows:

- Minor differences in the visibility of content elements (which requires weighing the average time cost of creation)
- Layout differences (such as horizontal and vertical layouts), for which the relative layout can be used for updating layout conditions
- Differences in text content, image content, or style effects

If the above approaches are not applicable, consider further refining the granularity of reusable components and achieving cross-list-item reuse using a global reuse pool.

**Positive example**

```
@Component
struct MiddleTextView {
  @ObjectLink item: ItemData;

  build() {
    Column() {
      Text('title')
        .visibility(this.item.isShowTitle)
      Text()
    }

    // ...
  }
}
```

#### Empty Reuse Cache Pool

When a custom component with reuse enabled still triggers a creation operation, it indicates a failure to obtain an instance from the reuse cache pool, meaning reuse did not take effect due to the absence of available instances of that type in the pool. Common situations are listed below:

- **Initial list scroll**
  An empty reuse cache pool during the initial list scroll is normal. This is because during initial rendering, all visible components need to be created by building new instances (**BuildItem**). No components have been scrolled off the viewport and recycled into the cache pool yet. Only after list items are scrolled through the viewable area will the system place them into the reuse cache pool. Subsequent list items entering the viewable area will prioritize obtaining and reusing (**BuildRecycle**) from the cache pool, thus improving performance.
- **Sudden increase in the list scrolling speed**
  When list items are scrolled quickly, if a large number of components are created via **BuildItem** and reuse behaviors (**BuildRecycle**) significantly decrease or disappear, it indicates that the reuse mechanism cannot respond to high-frequency scroll events in a timely manner. Frequent component creations during high-speed scrolling may cause a sharp increase in memory and page stuttering. For example, initially scrolling the list at a speed of one **ListItem** per frame: one **ListItem** scrolls off the viewport into the cache pool per frame, and one **ListItem** is reused per frame, forming a dynamic balance. If scrolling suddenly accelerates to two **ListItem** components per frame, the original cache pool can only meet the demand of reusing one **ListItem** per frame. As a result, it will reuse one **ListItem** and then create one.
  **Table 1** Potential issues during fast scrolling
  | Issue | Cause | Symptom |
  | --- | --- | --- |
  | Recycle lag | The scrolling speed exceeds the system's ability to recycle off-viewport components in time. | The cache pool cannot be populated, forcing new list items to be created via **BuildItem**. |
  | Cache pool overflow | An excessive number of components are generated for recycling in a short period, surpassing the cache's capacity limit. | Older cached instances are discarded, and new items still require creation. |

#### Stuttering Issues After Component Reuse

#### Time-Consuming Functions During Reuse

The reuse process triggers the component reuse lifecycle callback and content refresh. If reuse is successful but frame drops still occur, prioritize checking whether there are time-consuming functions during the reuse process and optimize these functions to quickly achieve performance gains.

**Typical trace analysis**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/N5fuIYGPQQmwa3kvYKs3Wg/en-us_image_0000002800268660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=55B0CE68463AB749EBAED35DEEEF5965C151FBE3000D66E847F127F3F34314EC)

In the above case, **BuildRecycle** is a typical callback for successful reuse. The excessive execution time here caused app frame drops. Although the current operation is inter-frame, the long execution time can still affect the execution of the next frame. Using time-consuming function detection, you can locate the specific time-consuming method.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/TFVSqJlRT46CSzJuHC7kcQ/en-us_image_0000002800108722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED3BE0C3E4246F3B3380274666E9D747587A112FB6ADE8B08BF779DCBFD9573F)

In this scenario, **stringify** in the **Index** file is identified as a performance bottleneck. This allows you to immediately pinpoint the root cause and address it through logic optimization or by implementing an asynchronous solution.

**Asynchronous solution**

[Application concurrency design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-app-concurrency-design)

#### Time-Consuming Refresh During Reuse

The update of the reuse process is the same as that of the criterion for status management. For details, see [Status Management Best Practices](https://developer.huawei.com/consumer/en/doc/best-practices/bpta-status-management).

#### Summary

You can use AppAnalyzer to diagnose component reuse issues in your app. Combined with the typical scenarios introduced in this topic—such as not using component reuse, incorrect component reuse, and overly fine-grained classification of **reuseId**—and the corresponding code analysis and optimization suggestions, you can conduct targeted performance optimization on component reuse issues. Note that the scenarios discussed here are abstract summaries of complex real-world problems. In actual service development, you should flexibly apply and adapt these strategies to achieve efficient and stable component reuse, thereby improving component rendering performance.
