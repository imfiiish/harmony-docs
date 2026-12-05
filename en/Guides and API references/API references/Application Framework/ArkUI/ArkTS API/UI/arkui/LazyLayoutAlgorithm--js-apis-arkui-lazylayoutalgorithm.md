---
title: "LazyLayoutAlgorithm"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-lazylayoutalgorithm
fileName: js-apis-arkui-lazylayoutalgorithm
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > arkui"
updated: "2026-12-02 11:59:58"
---
# LazyLayoutAlgorithm

Provides the details about the lazy loading layout algorithms supported by the [LazyDynamicLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazydynamiclayout) component, helping you customize measurement and arrangement of child components, obtain visible area information, and control the active state of child components.

The APIs of this module can be used only in the stage model.

**Since:** 26.0.0

#### Modules to Import

```
import { LazyLayoutAlgorithm, LazyCustomLayoutAlgorithm, LazyLayoutHelper, LazyLayoutDirection } from '@kit.ArkUI';
```

#### LazyLayoutAlgorithm

Basic layout algorithm type for the lazy loading dynamic layout container [LazyDynamicLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazydynamiclayout).

This type of variable can be assigned a specific layout algorithm class object, such as an object of the [LazyCustomLayoutAlgorithm](#lazycustomlayoutalgorithm) class.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### LazyLayoutDirection

Enumerates lazy loading layout directions.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FORWARD | 0 | Forward direction, indicating that the current layout is from the start to the end of the content. |
| BACKWARD | 1 | Backward direction, indicating that the current layout is from the end to the start of the content. |

#### LazyLayoutHelper

Lazy loading layout auxiliary class, which provides the layout direction and visible area position information.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### getViewStart

getViewStart(): number

Obtains the start position of the visible area. It can be used together with [getViewEnd](#getviewend) to determine the visible area range for custom measurement.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| number | Start position of the visible area. The unit is px. |

#### getViewEnd

getViewEnd(): number

Obtains the end position of the visible area. It can be used together with [getViewStart](#getviewstart) to determine the visible area range for custom measurement.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| number | End position of the visible area. The unit is px. |

#### getLazyLayoutDirection

getLazyLayoutDirection(): LazyLayoutDirection

Obtains the lazy loading layout direction. This API can be used to determine whether to start layout from the beginning or end of the content in custom measurement.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [LazyLayoutDirection](#lazylayoutdirection) | Lazy loading layout direction. |

#### setAdjustedOffset

setAdjustedOffset(offset: number): void

Sets an adjusted offset for lazy loading.

When parameters such as the number of layout columns and spacing change, this API needs to be called to adjust the offset to keep the relative position of the first child component in the visible area unchanged.

Take the vertical layout as an example. When the layout direction is **LazyLayoutDirection.FORWARD**, the offset set by this API is the adjustment value of the upper boundary of the container. When the layout direction is **LazyLayoutDirection.BACKWARD**, the offset set by this API is the adjustment value of the lower boundary of the container.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| offset | number | Yes | Adjusted offset. A positive value indicates that the position is adjusted towards the end of the content, and a negative value indicates that the position is adjusted towards the start of the content. The unit is px. |

#### setChildrenInactive

setChildrenInactive(children: number[]): void

Sets a child component to the inactive state.

If a child component is generated through [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-foreach) or [Repeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat) (with [virtualScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#virtualscroll) disabled), it will not be displayed after being set to the inactive state.

If a child component is generated through [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) or [Repeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat) (with [virtualScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#virtualscroll) enabled), it will be destroyed or recycled after being set to the inactive state.

[LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) or [Repeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat) (with [virtualScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#virtualscroll) enabled) supports only consecutive active child components. Setting a child component to the inactive state between two active child components does not take effect.

Child components outside the visible area are automatically set to the inactive state.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| children | number[] | Yes | Index array of child components to be set to the inactive state. An index must be a non-negative integer within the range [0, Total child components - 1]. The index outside this range does not take effect. |

#### LazyCustomLayoutAlgorithm

A custom lazy loading layout algorithm class. It supports custom measurement and arrangement of child components by overriding [onMeasure](#onmeasure) and [onLayout](#onlayout).

The object of the **LazyCustomLayoutAlgorithm** class can be used as the input parameter of the [LazyDynamicLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazydynamiclayout) component to specify a layout algorithm.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### constructor

constructor(option?: LazyCustomLayoutAlgorithmOptions)

Constructor of the custom lazy loading layout algorithm class.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| option | [LazyCustomLayoutAlgorithmOptions](#lazycustomlayoutalgorithmoptions) | No | Input parameters for constructing the custom lazy loading layout algorithm, which are used to set the axis direction of the layout algorithm. This parameter needs to be passed when the main axis direction needs to be specified. If not passed, the main axis direction is **Axis.Vertical**. |

#### onMeasure

onMeasure(self: FrameNode, constraint: LayoutConstraint, helper?: LazyLayoutHelper): void

Customizes the size of the child component to be measured. When the size of the lazy loading dynamic layout component is determined, the ArkUI framework will transfer the FrameNode, layout constraint, and lazy loading auxiliary object corresponding to the component to you through **onMeasure**. State variables should not be changed in this callback.

- In this callback, you can call the getChild() API of FrameNode to obtain the child component FrameNode and call the measure() API of FrameNode to measure the size of the child component. For details, see Example 1: Implementing Lazy-Loading Custom Layout of the LazyDynamicLayout component.
- When calling getChild() in this callback to obtain a child component, you must pass ExpandMode.LAZY_NOT_EXPAND to prevent lazy loading from becoming invalid due to full loading of child components. When calling getChildrenCount() to obtain the total number of child components, you must pass ChildrenCountMode.ALL_NOT_EXPAND to prevent lazy loading from becoming invalid due to full loading of child components.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| self | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#framenode-1) | Yes | Entity node of the lazy loading dynamic layout component in the component tree. |
| constraint | [LayoutConstraint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#layoutconstraint12) | Yes | Layout constraint used when the lazy loading dynamic layout component is measured. |
| helper | [LazyLayoutHelper](#lazylayouthelper) | No | Lazy loading layout auxiliary object, which provides the layout direction and visible area position information. If the value is **undefined**, lazy loading is not supported. The value of **helper** is **undefined** in the following scenarios: 1. Lazy loading is not supported when the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) component uses the multi-column mode or uses the section mode with any section being in multi-column format. 2. Lazy loading is not supported when any of [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9), [chainAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#chainanimation), and [scrollSnapAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollsnapalign10) is set for the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component. |

#### onLayout

onLayout(self: FrameNode, position: Position): void

Customizes the position of the child component to be arranged. When the position of the lazy loading dynamic layout component is determined, the ArkUI framework will transfer the FrameNode and layout position of the component to you through **onLayout**. State variables should not be changed in this callback.

- In this callback, you can call the getChild() API of FrameNode to obtain the child component FrameNode and call the layout() API of FrameNode to set the position of the child component. For details, see Example 1: Implementing Lazy-Loading Custom Layout of the LazyDynamicLayout component.
- When calling getChild() in this callback to obtain a child component, you must pass ExpandMode.LAZY_NOT_EXPAND to prevent lazy loading from becoming invalid due to full loading of child components. When calling getChildrenCount() to obtain the total number of child components, you must pass ChildrenCountMode.ALL_NOT_EXPAND to prevent lazy loading from becoming invalid due to full loading of child components.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| self | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#framenode-1) | Yes | Entity node of the lazy loading dynamic layout component in the component tree. |
| position | [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#position) | Yes | Position information used when the lazy loading dynamic layout component is laid out. |

**Example:**

For details, see [Example 1: Implementing Lazy-Loading Custom Layout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazydynamiclayout#example-1-implementing-lazy-loading-custom-layout) of the **LazyDynamicLayout** component.

#### LazyCustomLayoutAlgorithmOptions

Input parameters for constructing the custom lazy loading layout algorithm, which are used to set the main axis direction of the layout algorithm.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#axis) | No | Yes | Main axis direction of the lazy loading layout. **Axis.Vertical** is used for the vertical layout of the main axis, and **Axis.Horizontal** is used for the horizontal layout of the main axis. Default value: **Axis.Vertical** |
