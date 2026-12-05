---
title: "@system.mediaquery (Media Query)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-mediaquery
fileName: js-apis-system-mediaquery
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > Deprecated APIs"
updated: "2026-12-02 11:56:56"
---
# @system.mediaquery (Media Query)

The **mediaquery** module provides different styles for different media types.

- The APIs of this module are no longer maintained since API version 7. You are advised to use @ohos.mediaquery instead.
- The initial APIs of this module are supported since API version 3. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import mediaquery from '@system.mediaquery';
```

#### MediaQuery

Defines the MediaQuery API.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### matchMedia

matchMedia(condition: string): MediaQueryList

Creates a **MediaQueryList** object based on the query condition.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| condition | string | Yes | Query condition. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaQueryList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-mediaquery#mediaquerylist) | Created **MediaQueryList** object. For details, see the following description. |

**Example**

```
let mMediaQueryList = mediaquery.matchMedia('(max-width: 466)');
```

#### MediaQueryEvent

Defines a media query event.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Optional | Description |
| --- | --- | --- | --- |
| matches | boolean | No | Matching result. The value **true** means that the query condition is met, and **false** means the opposite. |

#### MediaQueryList

Represents media query list information.

#### Properties

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| media | string | Yes | Yes | Serialized media query condition. |
| matches | boolean | Yes | Yes | Matching result. The value **true** means that the query condition is met, and **false** means the opposite. |
| onchange | (matches: boolean) => void | Yes | Yes | Callback invoked when the matching result changes. **matches** indicates whether the media query condition is met. The value **true** means that the query condition is met, and **false** means the opposite. |

#### MediaQueryList.addListener

addListener(callback: (event: MediaQueryEvent) => void): void

Adds a listener for this **MediaQueryList** object. The listener must be added before **onShow** is called, that is, it must be added in the **onInit** or **onReady** API.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | (event: MediaQueryEvent) => void | Yes | Callback invoked when the query condition changes. |

**Example**

```
import mediaquery, { MediaQueryEvent } from '@system.mediaquery';
let mMediaQueryList = mediaquery.matchMedia('(max-width: 466)');

function maxWidthMatch(e: MediaQueryEvent): void {
  if(e.matches){
    // do something
  }
}
mMediaQueryList.addListener(maxWidthMatch);
```

#### MediaQueryList.removeListener

removeListener(callback: (event: MediaQueryEvent) => void): void

Removes the listener for this **MediaQueryList** object.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | (event: MediaQueryEvent) => void | Yes | Callback invoked when the query condition changes. |

**Example**

```
import mediaquery, { MediaQueryEvent } from '@system.mediaquery';
let mMediaQueryList = mediaquery.matchMedia('(max-width: 466)');

function maxWidthMatch(e: MediaQueryEvent): void {
  if(e.matches){
    // do something
  }
}
mMediaQueryList.removeListener(maxWidthMatch);
```
