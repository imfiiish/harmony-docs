---
title: "SwipeRefresherV2"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-swiperefresherv2
fileName: ohos-arkui-advanced-swiperefresherv2
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:58:55"
---
# SwipeRefresherV2

The **SwipeRefresherV2** component is used for content loading, which refers to obtaining and loading content. It is commonly used to display pull-to-refresh content.

This component is implemented based on [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2). Compared with [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1), state management V2 delivers enhanced capabilities for deep observation and management of data objects, and is no longer limited to the component level. With state management V2, you can more flexibly control the data and state of content loading through this component, achieving more efficient UI refresh.

- This component can only be used in the stage model.
- If [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are set for **SwipeRefresherV2**, the compilation toolchain will generate an additional node __Common__ and mount the universal attributes or universal events on __Common__, rather than directly applying them to **SwipeRefresherV2** itself. This may cause the set universal attributes or universal events to not take effect or behave unexpectedly. Therefore, it is not recommended to set universal attributes and universal events on **SwipeRefresherV2**.

**Since:** 26.0.0

#### Modules to Import

```
import { SwipeRefresherV2 } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### SwipeRefresherV2

SwipeRefresherV2({content?: string, isLoading: boolean})

Implements the pull-to-refresh feature. When the user pulls down the page, a content loading operation is triggered, that is, new content is obtained from the data source and dynamically displayed on the UI.

**Since:** 26.0.0

**Decorator:** @ComponentV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** The actual device types supported by this API (phone, PC/2-in-1 device, tablet, and TV) are fewer than those supported by its system capability (phone, PC/2-in-1 device, tablet, TV, and wearable). Due to hardware capability restrictions, calling this API on wearables results in a runtime exception indicating that the API is undefined.

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| content | string | No | @Param | Text displayed during content loading. Default value: empty string. **Note:** If the text exceeds the column width, it is truncated. |
| isLoading | boolean | Yes | @Require @Param | Whether the content is currently being loaded. **true**: The content is being loaded. **false**: The content is not being loaded. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### Examples

The **SwipeRefresherV2** component is supported since API version 26.0.0. The following example demonstrates different loading effects when the **content** attribute is set to an empty string or a non-empty string, and **isLoading** is set to **true** or **false**.

```
import { SwipeRefresherV2 } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  build(): void {
    Column() {
      SwipeRefresherV2({
        content: 'Loading...',
        isLoading: true
      })
      SwipeRefresherV2({
        content: '',
        isLoading: true
      })
      SwipeRefresherV2({
        content: 'Loading...',
        isLoading: false
      })
    }
  }
}
```
