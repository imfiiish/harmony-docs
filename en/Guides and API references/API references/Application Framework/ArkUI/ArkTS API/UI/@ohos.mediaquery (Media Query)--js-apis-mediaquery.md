---
title: "@ohos.mediaquery (Media Query)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-mediaquery
fileName: js-apis-mediaquery
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:42"
---
# @ohos.mediaquery (Media Query)

The **mediaquery** module provides different styles for different media types.

- The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- This module cannot be used in the file declaration of the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability). In other words, the APIs of this module can be used only after a component instance is created; they cannot be called in the lifecycle of the UIAbility.
- The functionality of this module depends on UI context. This means that the APIs of this module cannot be used where [the UI context is ambiguous](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

#### Modules to Import

```
import { mediaquery } from '@kit.ArkUI';
```

#### mediaquery.matchMediaSync(deprecated)

matchMediaSync(condition: string): MediaQueryListener

Sets the media query condition. This API returns the corresponding media query listener.

- This API is supported since API version 7 and deprecated since API version 18. You are advised to use [matchMediaSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-mediaquery#matchmediasync) instead. Before calling this API, you need to obtain the [MediaQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-mediaquery) object using the [getMediaQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmediaquery) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getMediaQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmediaquery) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [MediaQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-mediaquery) object associated with the current UI context.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| condition | string | Yes | Media query condition. For details, see [Syntax](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-media-query#syntax). |

**Return value**

| Type | Description |
| --- | --- |
| [MediaQueryListener](#mediaquerylistener) | Media query listener, which is used to register or unregister the listening callback. |

**Example**

```
import { mediaquery } from '@kit.ArkUI';

let listener: mediaquery.MediaQueryListener = mediaquery.matchMediaSync('(orientation: landscape)'); // Listen for landscape events.
```

#### MediaQueryListener

Implements the media query listener, including the first query result when the listener is applied for. The specified media query condition, for example, **'(width <= 600vp)'**, is compared system information. If related information is not initialized during the first query, **matches** returns **false**.

Inherits from [MediaQueryResult](#mediaqueryresult).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### on('change')

on(type: 'change', callback: Callback<MediaQueryResult>): void

Registers a media query listener. The callback is triggered when the media attributes change.

The **on** or **off** function cannot be called in the registered callback.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Listener type. The value is fixed at **'change'**. |
| callback | Callback<[MediaQueryResult](#mediaqueryresult)> | Yes | Callback registered with media query. |

**Example**

For details, see [off('change')](#offchange).

#### off('change')

off(type: 'change', callback?: Callback<MediaQueryResult>): void

Unregisters a media query listener, so that no callback is triggered when the media attributes change.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Listener type. The value is fixed at **'change'**. |
| callback | Callback<[MediaQueryResult](#mediaqueryresult)> | No | Callback to unregister. If this parameter is not specified, all callbacks under this handle are unregistered. |

**Example**

```
import { mediaquery } from '@kit.ArkUI';

let listener: mediaquery.MediaQueryListener = this.getUIContext().getMediaQuery().matchMediaSync('(orientation: landscape)'); // Listen for landscape events.
function onPortrait(mediaQueryResult:mediaquery.MediaQueryResult) {
  if (mediaQueryResult.matches) {
    // do something here
  } else {
    // do something here
  }
}
listener.on('change', onPortrait) // Register the media query listener.
listener.off('change', onPortrait) // Unregister the callback.
```

#### MediaQueryResult

Represents the media query result.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| matches | boolean | Yes | No | Whether the media query condition is met. The value **true** means that the query conditions are met, and **false** means the opposite. |
| media | string | Yes | No | Media query condition. |

#### Example

You are advised to use the [getMediaQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmediaquery) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [MediaQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-mediaquery) object associated with the current UI context.

```
import { mediaquery } from '@kit.ArkUI';

@Entry
@Component
struct MediaQueryExample {
  @State color: string = '#DB7093'
  @State text: string = 'Portrait'
  listener: mediaquery.MediaQueryListener = this.getUIContext().getMediaQuery().matchMediaSync('(orientation: landscape)'); // Listen for landscape events. The mediaquery.matchMediaSync API is deprecated. You are advised to use this.getUIContext().getMediaQuery().matchMediaSync() instead.

  onPortrait(mediaQueryResult:mediaquery.MediaQueryResult) {
    if (mediaQueryResult.matches) {
      this.color = '#FFD700'
      this.text = 'Landscape'
    } else {
      this.color = '#DB7093'
      this.text = 'Portrait'
    }
  }

  aboutToAppear() {
    let portraitFunc = (mediaQueryResult: mediaquery.MediaQueryResult): void => this.onPortrait(mediaQueryResult)
    // Register the callback.
    this.listener.on('change', portraitFunc);
  }

  aboutToDisappear() {
    // Unregister the callback.
    this.listener.off('change');
  }

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Text(this.text).fontSize(24).fontColor(this.color)
    }
    .width('100%').height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/ogt5Zt8sR2OV1aKs4ZR8pw/en-us_image_0000002828550763.png?HW-CC-KV=V1&HW-CC-Date=20261205T130523Z&HW-CC-Expire=31536000000&HW-CC-Sign=925104CC3312C61ED67D41BCB524E66C096F765A6DC908E654F51F7EDCDAEF8F)
