---
title: "@ohos.accessibility.GesturePath (Gesture Path)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-accessibility-gesturepath
fileName: js-apis-accessibility-gesturepath
lang: en
section: "Guides and API references > API references > Application Framework > Accessibility Kit > ArkTS APIs"
updated: "2026-12-02 11:55:32"
---
# @ohos.accessibility.GesturePath (Gesture Path)

The **GesturePath** module provides APIs for creating gesture path information required for an accessibility application to inject gestures.

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { GesturePath } from '@kit.AccessibilityKit';
```

#### GesturePath

Defines a gesture path.

**System capability**: SystemCapability.BarrierFree.Accessibility.Core

#### Properties

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| points | Array<[GesturePoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-accessibility-gesturepoint#gesturepoint)> | No | No | Gesture touch point. |
| durationTime | number | No | No | Total gesture duration, in milliseconds. |

#### constructor(deprecated)

constructor(durationTime: number);

Defines a constructor used to create a **GesturePath** instance.

This API is supported since API version 9 and deprecated since API version 12. Related capabilities are no longer available in the system.

**System capability**: SystemCapability.BarrierFree.Accessibility.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| durationTime | number | Yes | Total gesture duration, in milliseconds. |

**Example**

```
import { GesturePath } from '@kit.AccessibilityKit';

let gesturePath = new GesturePath(20);
```
