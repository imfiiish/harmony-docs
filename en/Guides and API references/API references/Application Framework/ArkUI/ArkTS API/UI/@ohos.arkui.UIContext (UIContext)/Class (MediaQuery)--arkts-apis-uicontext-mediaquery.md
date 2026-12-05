---
title: "Class (MediaQuery)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-mediaquery
fileName: arkts-apis-uicontext-mediaquery
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:17"
---
# Class (MediaQuery)

Provides different styles for different media types.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 10.
- In the following API examples, you must first use [getMediaQuery()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmediaquery) in **UIContext** to obtain a **MediaQuery** instance, and then call the APIs using the obtained instance.

#### matchMediaSync

matchMediaSync(condition: string): mediaQuery.MediaQueryListener

Sets the media query criteria and returns the corresponding listening handle.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| condition | string | Yes | Media query condition. For details, see [Syntax](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-media-query#syntax). |

**Return value**

| Type | Description |
| --- | --- |
| [mediaQuery.MediaQueryListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-mediaquery#mediaquerylistener) | Listening handle to a media event, which is used to register or unregister the listening callback. |

**Example**

See the example for [mediaquery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-mediaquery#example).
