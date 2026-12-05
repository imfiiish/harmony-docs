---
title: "LazyDynamicLayout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazydynamiclayout
fileName: ts-container-lazydynamiclayout
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Scrolling and Swiping"
updated: "2026-12-02 11:58:30"
---
# LazyDynamicLayout

This component implements a dynamic layout container that supports lazy loading and allows developers to customize the layout algorithm. It is suitable for scenarios where a large number of child components need to be displayed in a scrollable component. By loading and laying out only the child components within the visible area on demand, it reduces the first frame rendering time and memory overhead.

Its parent components are limited to [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow), [FlowItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flowitem), or [LazyColumnLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazycolumnlayout), and it can be wrapped in a [custom component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components) or [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) and then applied to the preceding components.

- The interfaces of this module can only be used under the Stage model.
- The conditions under which this component supports lazy loading under different parent components are as follows:
  1. Under the WaterFlow component, lazy loading is supported only when this component is used in the single-column mode of the WaterFlow component or in a single-column segment scenario in segmented layout.
  2. Under the List component, when lanes is greater than 1, chainAnimation is set to true, or scrollSnapAlign is set to a value other than ScrollSnapAlign.NONE, the List does not use the nested lazy loading measurement process. This component is measured as a common child item, and the lazy loading function is invalidated.
  3. When this component is used under the Scroll, List, or WaterFlow component, the scroll direction (horizontal or vertical) of Scroll, List, or WaterFlow must be the same as the layout direction of this component. If the layout directions differ, the application crashes.
  4. When this component is encapsulated through FlowItem, LazyColumnLayout, a custom component, or NodeContainer, the lazy loading behavior depends on the configuration conditions of the upper-level scrollable component (such as WaterFlow, Scroll, or** **List).
- The parent component here refers to the upper-level scrollable component closest to the current component. For the specific meaning in other documents, refer to the corresponding content.

**Since:** 26.0.0

#### Child Components

Child components are supported.

#### APIs

LazyDynamicLayout(algorithm: LazyLayoutAlgorithm)

Defines a lazy-loading dynamic layout container.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| algorithm | [LazyLayoutAlgorithm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-lazylayoutalgorithm#lazylayoutalgorithm-1) | Yes | Layout algorithm for the lazy-loading dynamic layout component. An instance of the **LazyLayoutAlgorithm** type must be passed in. You can customize the measurement and layout logic by inheriting [LazyCustomLayoutAlgorithm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-lazylayoutalgorithm#lazycustomlayoutalgorithm). When obtaining child components or the total number of child components in a custom algorithm, use [ExpandMode.LAZY_NOT_EXPAND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#expandmode15) and [ChildrenCountMode.ALL_NOT_EXPAND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#childrencountmode) respectively to prevent full loading from disabling lazy loading. |

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

When the layout algorithm is [LazyCustomLayoutAlgorithm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-lazylayoutalgorithm#lazycustomlayoutalgorithm), the [setMeasuredSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#setmeasuredsize12) method of the **LazyDynamicLayout** component's [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#framenode-1) takes precedence over the [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size) and [border](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border) attributes, and the [measure](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#measure12) and [layout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#layout12) methods of the child component's [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#framenode-1) take precedence over the [ignoreLayoutSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#ignorelayoutsafearea20) attribute. After the custom algorithm completes measurement or layout, the framework no longer executes the default measurement or layout process, but instead adopts the size and position set by the custom algorithm.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### onVisibleIndexesChange

onVisibleIndexesChange(callback: [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<number[]> | undefined)

Sets the **onVisibleIndexesChange** callback. This callback is triggered when the list of child component indexes in the visible area of **LazyDynamicLayout** changes, and returns the list of child component indexes in the visible area.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<number[]> \| undefined | Yes | Callback triggered when the list of child component indexes in the visible area of **LazyDynamicLayout** changes. Returns the list of child component indexes in the visible area. When the input parameter is **undefined**, the listener is canceled. |

#### Example

#### Example 1: Implementing Lazy-Loading Custom Layout

A custom lazy-loading list layout is implemented through the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) and **LazyDynamicLayout** components, and the index is called back through [onVisibleIndexesChange](#onvisibleindexeschange) when the visible area changes.

**LazyListLayout** implements a custom lazy loading list layout algorithm. In the layout algorithm, the [setAdjustedOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-lazylayoutalgorithm#setadjustedoffset) API is used to ensure that the position of the first child component in the visible area remains unchanged when the spacing between child components changes.

**MyDataSource** implements the [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) data source API [IDataSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach#idatasource), which is used to provide child components to **LazyDynamicLayout** through **LazyForEach**.

The **LazyDynamicLayout** component is added since API version 26.0.0.

```
import { LazyDynamicLayout, LazyDynamicLayoutAttribute } from '@kit.ArkUI';
import { MyDataSource } from './MyDataSource';
import { LazyListLayout } from './LazyListLayout';

// Custom lazy-loading list layout component.
@Component
struct MyLazyListLayout {
  // Spacing size. Use @Watch to monitor changes, triggering the onSpaceChange method when changed.
  @Prop @Watch('onSpaceChange') space: number;
  arr: MyDataSource<string> = new MyDataSource<string>();
  private itemHeight: number = 100;
  // Lazy layout algorithm instance. Convert the height to pixel units.
  private lazyAlgorithm: LazyListLayout = new LazyListLayout(this.getUIContext().vp2px(this.itemHeight));

  // Update the spacing value in the layout algorithm when the spacing changes.
  onSpaceChange(): void {
    this.lazyAlgorithm.setSpace(this.getUIContext().vp2px(this.space));
  }

  aboutToAppear(): void {
    this.lazyAlgorithm.setSpace(this.getUIContext().vp2px(this.space));
  }

  build() {
    // Use the LazyDynamicLayout component and pass in the lazy layout algorithm.
    LazyDynamicLayout(this.lazyAlgorithm) {
      LazyForEach(this.arr, (item: string) => {
        Text(item)
          .height(this.itemHeight)
          .width('100%')
          .borderRadius(8)
          .backgroundColor('#E0E0FF')
          .padding(10)
      })
    }
    // Listen for changes in the indexes of child components in the visible area.
    .onVisibleIndexesChange((child: number[]) => {
      console.info(`onVisibleIndexesChange:start:${child}`);
    })
  }
}

// Define the group data interface.
interface GroupData {
  title: string;
  data: MyDataSource<string>;
}

// Main page component.
@Entry
@Component
struct CustomListLayoutTest {
  @State groupArr: GroupData[] = []; // Group data array.
  @State space: number = 5; // List item spacing.

  aboutToAppear(): void {
    for (let i = 0; i < 3; i++) {
      let data = new MyDataSource<string>();
      for (let j = 0; j < 10; j++) {
        data.pushData('item' + j.toString());
      }
      this.groupArr.push({ title: 'group' + i.toString(), data: data });
    }
  }

  build() {
    Stack({ alignContent: Alignment.Bottom }) {
      List() {
        ForEach(this.groupArr, (item: GroupData) => {
          ListItem() {
            Text(item.title).margin({ top: 20, bottom: 8 })
          }
          // Use the custom lazy-loading layout component.
          MyLazyListLayout({ arr: item.data, space: this.space })
        })
      }
      .layoutWeight(1)
      .padding({ left: 12, right: 12 })
      .height('100%')
      .width('100%')

      Button('Space:' + this.space.toString())
        .onClick(() => {
          // Switch the spacing between 5 and 10, and keep the position of the first child component in the visible area unchanged before and after the switch.
          this.space = this.space === 5 ? 10 : 5;
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

```
// LazyListLayout.ets
// Import layout-related interfaces and classes.
import { LayoutConstraint, LazyLayoutHelper, LazyCustomLayoutAlgorithm, ExpandMode, ChildrenCountMode,
  LazyLayoutDirection } from '@kit.ArkUI';

// Custom lazy-loading list layout algorithm, inherited from LazyCustomLayoutAlgorithm.
export class LazyListLayout extends LazyCustomLayoutAlgorithm {
  private itemHeight: number = 320; // Height of each list item (in pixels).
  private totalHeight: number = 0; // Total height of the list.
  private childCnt: number = 0; // Total number of child components.
  private startIndex: number = -1; // Start index of the current visible area.
  private endIndex: number = -1; // End index of the current visible area.
  private space: number = 0; // Current spacing size.
  private prevSpace: number = 0; // Previous spacing value.
  selfNode?: FrameNode; // Reference to the own FrameNode.

  // Constructor that receives the list item height parameter.
  constructor(itemHeight: number) {
    super();
    this.itemHeight = itemHeight;
  }

  // Set the list item spacing.
  setSpace(value: number): void {
    if (this.space == value) {
      return;
    }
    this.prevSpace = this.space;
    this.space = value;
    // Trigger layout recalculation.
    this.selfNode?.setNeedsLayout();
  }

  // Measure child components and calculate the component size.
  onMeasure(self: FrameNode, constraint: LayoutConstraint, helper?: LazyLayoutHelper): void {
    // Obtain the total number of child components. The getChildrenCount API uses ChildrenCountMode.ALL_NOT_EXPAND to avoid full loading of child components when obtaining the total count, which would cause lazy loading to fail.
    this.childCnt = self.getChildrenCount(ChildrenCountMode.ALL_NOT_EXPAND);
    this.selfNode = self;
    // If no lazy loading helper is available, measure all child components.
    if (!helper) {
      this.measureAllChildren(self, constraint);
      self.setMeasuredSize({ width: constraint.maxSize.width, height: this.totalHeight });
      this.prevSpace = this.space;
      return;
    }

    // Obtain the start and end positions of the visible area.
    let viewStart = helper.getViewStart();
    let viewEnd = helper.getViewEnd();
    let prevTotalHeight = this.totalHeight;
    // Calculate the total list height: child component count * (child component height + spacing) - last spacing.
    this.totalHeight = Math.max(this.childCnt * (this.itemHeight + this.space) - this.space, 0);
    // Forward layout (top to bottom).
    if (helper.getLazyLayoutDirection() == LazyLayoutDirection.FORWARD) {
      // If the spacing changes, adjust the offset to keep the position of the first child component in the visible area unchanged.
      if (this.startIndex > 0 && this.startIndex < this.childCnt && this.prevSpace != this.space) {
        let adjustStartOffset = this.startIndex * (this.prevSpace - this.space);
        console.info(`Top setAdjustedOffset:${adjustStartOffset}`);
        helper.setAdjustedOffset(adjustStartOffset);
        viewStart -= adjustStartOffset;
        viewEnd -= adjustStartOffset;
      }
    } else {
      // Reverse layout (bottom to top).
      if (this.endIndex >= 0 && this.endIndex < this.childCnt - 1 && this.prevSpace != this.space) {
        let adjustEndOffset = (this.childCnt - 1 - this.endIndex) * (this.space - this.prevSpace);
        let adjustStartOffset = this.totalHeight - prevTotalHeight - adjustEndOffset;
        console.info(`Bottom setAdjustedOffset:${adjustEndOffset}`);
        helper.setAdjustedOffset(adjustEndOffset);
        viewStart += adjustStartOffset;
        viewEnd += adjustStartOffset;
      } else if (this.totalHeight != prevTotalHeight) {
        let adjustOffset = this.totalHeight - prevTotalHeight;
        viewStart += adjustOffset;
        viewEnd += adjustOffset;
      }
    }
    this.prevSpace = this.space;

    // If the visible area is not within the content range, clear the indexes.
    if (viewStart > this.totalHeight || viewEnd < 0 || this.childCnt == 0) {
      this.startIndex = -1;
      this.endIndex = -1;
      this.totalHeight = Math.max(this.childCnt * (this.itemHeight + this.space) - this.space, 0);
      self.setMeasuredSize({ width: constraint.maxSize.width, height: this.totalHeight });
      return;
    }

    // Calculate the start and end indexes of the visible area.
    let prevStartIndex = this.startIndex;
    let prevEndIndex = this.endIndex;
    this.startIndex = Math.floor(viewStart / (this.itemHeight + this.space));
    this.startIndex = Math.max(this.startIndex, 0);
    this.endIndex = Math.floor(viewEnd / (this.itemHeight + this.space));
    this.endIndex = Math.min(this.endIndex, this.childCnt - 1);

    // Measure child components in the visible area.
    for (let i = this.startIndex; i <= this.endIndex; i++) {
      // Use the ExpandMode.LAZY_NOT_EXPAND parameter when calling getChild to avoid full loading of child components, which would cause lazy loading to fail.
      let child = self.getChild(i, ExpandMode.LAZY_NOT_EXPAND);
      if (child) {
        child.measure(constraint);
      } else {
        console.error(`Get child[${i}] error`);
      }
    }

    // Collect the indexes of child components to be recycled.
    let recycleList: number[] = [];
    // If the start index moves backward, recycle the previous child components.
    if (prevStartIndex < this.startIndex) {
      for (let i = prevStartIndex; i < this.startIndex; i++) {
        recycleList.push(i);
      }
    }
    // If the end index moves forward, recycle the subsequent child components.
    if (prevEndIndex > this.endIndex) {
      for (let i = this.endIndex + 1; i <= prevEndIndex; i++) {
        recycleList.push(i);
      }
    }
    // Set the child components that are no longer visible to the inactive state.
    helper.setChildrenInactive(recycleList);
    // Set the measured size.
    self.setMeasuredSize({ width: constraint.maxSize.width, height: this.totalHeight });
  }

  // Measure all child components (non-lazy loading mode).
  private measureAllChildren(self: FrameNode, constraint: LayoutConstraint): void {
    for (let i = 0; i < this.childCnt; i++) {
      let child = self.getChild(i, ExpandMode.LAZY_NOT_EXPAND);
      if (child) {
        child.measure(constraint);
      } else {
        console.error(`Get child[${i}] error`);
      }
    }

    this.startIndex = 0;
    this.endIndex = this.childCnt - 1;
    this.totalHeight = Math.max(this.childCnt * (this.itemHeight + this.space) - this.space, 0);
  }

  // Layout method that determines the position of each child component.
  onLayout(self: FrameNode): void {
    if (this.childCnt == 0) {
      return;
    }
    // Layout the child components within the visible area.
    for (let i = this.startIndex; i <= this.endIndex; i++) {
      let child = self.getChild(i, ExpandMode.LAZY_NOT_EXPAND);

      child?.layout({ x: 0, y: i * (this.itemHeight + this.space) });
    }
  }
}
```

```
// MyDataSource.ets
// Basic data source class that implements the IDataSource interface.
export class BasicDataSource<T> implements IDataSource {
  private listeners: DataChangeListener[] = [];
  protected dataArray: T[] = [];

  public totalCount(): number {
    return this.dataArray.length;
  }

  public getData(index: number): T {
    return this.dataArray[index];
  }

  registerDataChangeListener(listener: DataChangeListener): void {
    if (this.listeners.indexOf(listener) < 0) {
      console.info('add listener');
      this.listeners.push(listener);
    }
  }

  unregisterDataChangeListener(listener: DataChangeListener): void {
    const pos = this.listeners.indexOf(listener);
    if (pos >= 0) {
      console.info('remove listener');
      this.listeners.splice(pos, 1);
    }
  }

  notifyDataReload(): void {
    this.listeners.forEach(listener => {
      listener.onDataReloaded();
    });
  }

  notifyDataAdd(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataAdd(index);
    });
  }

  notifyDataChange(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataChange(index);
    });
  }

  notifyDataDelete(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataDelete(index);
    });
  }

  notifyDataMove(from: number, to: number): void {
    this.listeners.forEach(listener => {
      listener.onDataMove(from, to);
    });
  }

  notifyDatasetChange(operations: DataOperation[]): void {
    this.listeners.forEach(listener => {
      listener.onDatasetChange(operations);
    });
  }
}

export class MyDataSource<T> extends BasicDataSource<T> {
  public shiftData(): void {
    this.dataArray.shift();
    this.notifyDataDelete(0);
  }

  public unshiftData(data: T): void {
    this.dataArray.unshift(data);
    this.notifyDataAdd(0);
  }

  public pushData(data: T): void {
    this.dataArray.push(data);
    this.notifyDataAdd(this.dataArray.length - 1);
  }

  public popData(): void {
    if (this.dataArray.length > 0) {
      this.dataArray.pop();
      this.notifyDataDelete(this.dataArray.length);
    }
  }

  public clearData(): void {
    this.dataArray = [];
    this.notifyDataReload();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/pQnKI1SSRTCCOri46xKG7Q/en-us_image_0000002828551001.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2C6AF8A032EBF1F769A38E42A8DF4E4B5F8B8D85AF0E278E26A717085C6E9FE)
