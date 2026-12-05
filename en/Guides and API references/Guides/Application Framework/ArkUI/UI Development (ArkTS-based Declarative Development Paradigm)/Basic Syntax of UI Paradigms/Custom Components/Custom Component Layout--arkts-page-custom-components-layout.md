---
title: "Custom Component Layout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-custom-components-layout
fileName: arkts-page-custom-components-layout
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Custom Components"
updated: "2026-12-02 11:51:46"
---
# Custom Component Layout

If the system-provided layout components (such as [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex), [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column), [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row), etc.) cannot meet complex layout requirements, or if you want to customize the calculation of the size and position of child components within a component, you are advised to use the following APIs in a custom component:

- [onMeasureSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-layout#onmeasuresize10): invoked upon layout. You can add custom logic in this callback to calculate the size of child components within the custom component and return the size information of the custom component. It is executed before onPlaceChildren.
- [onPlaceChildren](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-layout#onplacechildren10): invoked upon layout. You can add custom logic in this callback to set the positions of child components within the custom component.

In the following example, the Index page contains a custom component that implements custom layout, and the child components of this custom component are passed in through a builder defined within the Index page.

In the custom component, **onMeasureSize** and **onPlaceChildren** are called to set the size and position of child components. For example, in this sample, the component size is initialized to **100** in **onMeasureSize**, and each subsequent child component's size is increased by half of the previous child component's size, achieving an incremental sizing effect. In **onPlaceChildren**, **startPos** is defined as **300**, and the position of each child component is set to **startPos** minus the child component's own height, so that the bottom-right corners of all child components align at the vertex position (300, 300), achieving a **Stack**-like component that displays child components starting from the bottom-right corner.

**Example**

```
// xxx.ets
@Entry
@Component
struct Index {
  build() {
    Column() {
      CustomLayout({ builder: columnChildren })
    }
  }
}

// Pass multiple components in a builder as level-1 child components of the custom component (that is, container components for example, <Column>, are not included).
@Builder
function columnChildren() {
  ForEach([1, 2, 3], (index: number) => { // LazyForEach is not supported.
    Text('S' + index)
      .fontSize(30)
      .width(100)
      .height(100)
      .borderWidth(2)
      .offset({ x: 10, y: 20 })
  })
}

@Component
struct CustomLayout {
  @Builder
  doNothingBuilder() {
  };

  @BuilderParam builder: () => void = this.doNothingBuilder;
  result: SizeResult = {
    width: 0,
    height: 0
  };

  // Step 1: Calculate the size of each child component.
  onMeasureSize(selfLayoutInfo: GeometryInfo, children: Array<Measurable>, constraint: ConstraintSizeOptions) {
    let size = 100;
    children.forEach((child) => {
      let result: MeasureResult = child.measure({ minHeight: size, minWidth: size, maxWidth: size, maxHeight: size })
      size += result.width / 2;
    })
    // this.result represents the custom component's own size.
    this.result.width = 100;
    this.result.height = 400;
    return this.result;
  }
  // Step 2: Place the child components.
  onPlaceChildren(selfLayoutInfo: GeometryInfo, children: Array<Layoutable>, constraint: ConstraintSizeOptions) {
    let startPos = 300;
    children.forEach((child) => {
      let pos = startPos - child.measureResult.height;
      child.layout({ x: pos, y: pos })
    })
  }

  build() {
    this.builder()
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/S-wV2ESHTqWaqXVT2wGicA/en-us_image_0000002800108706.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=72595A2AC5A70D3523827BBFC6A7E794647ADA7181A16EC2464151301FB45BF8)
