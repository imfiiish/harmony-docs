---
title: "Node Inspector Label"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-inspector-label
fileName: ts-universal-attributes-inspector-label
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Others"
updated: "2026-12-02 11:59:51"
---
# Node Inspector Label

Sets an inspector label for a component node. The label, as a custom identifier of the node, is displayed in the Inspector component tree of DevEco Studio, helping you distinguish nodes of the same type, quickly locate components during debugging, and improve development and analysis efficiency.

**Since:** 26.0.0

#### inspectorLabel

inspectorLabel(label: string | undefined): T

Sets the inspector label of a component. If not set, the component inspector label defaults to an empty string. If this API is called multiple times for the same component, the later label overwrites the previous one.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| label | string \| undefined | Yes | Inspector label of the component. It must be unique within the entire app so that nodes can be accurately located and distinguished during debugging. If this API is called multiple times for the same component, the later label overwrites the previous one. If **undefined** is passed, the inspector label is cleared. The inspector label defaults to an empty string. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component, which can be used for chained calls. |

**Example**

```
@Entry
@Component
struct ComponentPage {
  build() {
    Column() {
      Text('Hello World')
        .fontSize(20)
        .inspectorLabel('TEXT')
        .onClick(() => {
          console.info(`Text is clicked`);
        })
    }
    .width('100%')
    .height('100%')
  }
}
```
