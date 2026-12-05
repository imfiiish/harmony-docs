---
title: "Visual Effect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect
fileName: ts-universal-attributes-filter-effect
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Visual Effects and Blur"
updated: "2026-12-02 12:00:10"
---
# Visual Effect

The visual effect attributes set filter effects (such as blur and pixel stretch) and non-filter effects (such as point light) for components.

- The initial APIs of this module are supported since API version 12. Updates will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### visualEffect

visualEffect(effect: VisualEffect): T

Sets a visual effect that is not a filter effect.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| effect | [VisualEffect](#visualeffect-1) | Yes | Visual effect. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### backgroundFilter

backgroundFilter(filter: Filter): T

Sets the visual effect of the background filter.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [Filter](#filter) | Yes | Visual effect of the background filter. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### foregroundFilter

foregroundFilter(filter: Filter): T

Sets the visual effect of the foreground (content) filter.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [Filter](#filter) | Yes | Visual effect of the foreground (content) filter. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### compositingFilter

compositingFilter(filter: Filter): T

Sets the visual effect of the compositing filter.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [Filter](#filter) | Yes | Visual effect of the compositing filter. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### materialFilter23+

materialFilter(filter: Filter | undefined): T

Sets the system material filter effect. The system material filter is rendered prior to [backgroundFilter](#backgroundfilter), so it occupies a layer beneath **backgroundFilter**.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Atomic service API:** This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [Filter](#filter) \| undefined | Yes | Visual effect of the system material filter. When this parameter is set to **undefined**, no system material filter is applied. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Filter

type Filter = import('../api/@ohos.graphics.uiEffect').default.Filter

Represents a filter object.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| import('../api/@ohos.graphics.uiEffect').default.[Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uieffect#filter) | Used to apply the specified visual effect to the target component. |

#### VisualEffect

type VisualEffect = import('../api/@ohos.graphics.uiEffect').default.VisualEffect

Represents a visual effect configuration object.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| import('../api/@ohos.graphics.uiEffect').default.[VisualEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uieffect#visualeffect) | Used to apply the specified visual effect to the target component. |

#### Example

This example demonstrates how to apply blur effects using **foregroundFilter**, **backgroundFilter**, and **compositingFilter**.

```
// xxx.ets
import { uiEffect } from '@kit.ArkGraphics2D';

@Entry
@Component
struct FilterEffectExample {
  @State filterTest1: uiEffect.Filter = uiEffect.createFilter().blur(10);
  @State filterTest2: uiEffect.Filter = uiEffect.createFilter().blur(10);
  @State filterTest3: uiEffect.Filter = uiEffect.createFilter().blur(10);

  build() {
    Column({ space: 15 }) {

      Text('foregroundFilter').fontSize(20).width('75%').fontColor('#DCDCDC')
      Text('Foreground filter')
        .width(100)
        .height(100)
        .backgroundColor('#ADD8E6')
        // Replace $r("app.media.app_icon") with the resource file you use.
        .backgroundImage($r("app.media.app_icon"))
        .backgroundImageSize({ width: 80, height: 80 })
        .foregroundFilter(this.filterTest1) // Set the blur effect using foregroundFilter.

      Text('backgroundFilter').fontSize(20).width('75%').fontColor('#DCDCDC')
      Text('Background filter')
        .width(100)
        .height(100)
        .backgroundColor('#ADD8E6')
        // Replace $r("app.media.app_icon") with the resource file you use.
        .backgroundImage($r("app.media.app_icon"))
        .backgroundImageSize({ width: 80, height: 80 })
        .backgroundFilter(this.filterTest2) // Set the blur effect using backgroundFilter.

      Text('compositingFilter').fontSize(20).width('75%').fontColor('#DCDCDC')
      Text('Compositing filter')
        .width(100)
        .height(100)
        .backgroundColor('#ADD8E6')
        // Replace $r("app.media.app_icon") with the resource file you use.
        .backgroundImage($r("app.media.app_icon"))
        .backgroundImageSize({ width: 80, height: 80 })
        .compositingFilter(this.filterTest3) // Set the blur effect using compositingFilter.
    }
    .height('100%')
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/_XALD6_LRbuKlgX-5dK9EQ/en-us_image_0000002828550865.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA62E8ED447A666D9A89304E3225EA22891F4BBEBAAC849546741BAB91FE5EC7)
