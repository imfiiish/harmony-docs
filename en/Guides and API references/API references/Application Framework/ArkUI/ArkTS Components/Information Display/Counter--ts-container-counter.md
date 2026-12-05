---
title: "Counter"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-counter
fileName: ts-container-counter
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Information Display"
updated: "2026-12-02 11:56:59"
---
# Counter

The **Counter** component provides increment and decrement operations. It is suitable for scenarios that require frequent value changes, such as product quantity selection and parameter adjustment, helping users adjust values quickly and intuitively.

- This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.
- This component supports [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) since API version 26.0.0.

#### Child Components

Supported

#### APIs

Counter()

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### enableInc10+

enableInc(value: boolean)

Sets whether to enable the increment button.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to disable or enable the "increase" button. Default value: **true**, where **true** indicates enabled for the "increase" button and **false** indicates disabled for the "increase" button. |

#### enableDec10+

enableDec(value: boolean)

Sets whether to enable the decrement button.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to disable or enable the "decrease" button. Default value: **true**, where **true** indicates enabled for the "decrease" button and **false** indicates disabled for the "decrease" button. |

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events), the following events are supported.

#### onInc

onInc(event: VoidCallback)

Invoked when the value increases.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback for the value increase of Counter. |

#### onDec

onDec(event: VoidCallback)

Invoked when the value decreases.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback for the Counter value decrease. |

#### Example

This example shows the basic usage of the **Counter** component. Tap the **+** and **-** buttons to change the counter value.

```
// xxx.ets
@Entry
@Component
struct CounterExample {
  @State counterValue1: number = 0;
  @State counterValue2: number = 0;

  build() {
    Column({ space: 50 }) {
      Counter() {
        Text(this.counterValue1.toString())
      }
      .onInc(() => {
        this.counterValue1++;
      })
      .onDec(() => {
        this.counterValue1--;
      })

      Counter() {
        Text(this.counterValue2.toString())
      }
      .onInc(() => {
        this.counterValue2++;
      })
      .onDec(() => {
        this.counterValue2--;
      })
      .enableInc(true)
      .enableDec(false)
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/rQgEQZtcTRelo9nxdM_VzA/en-us_image_0000002828671187.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=F984464A4DD287B82871042EBD7861CFDAD0DA435B98004AB18B75468BA521C0)
