---
title: "@ohos.accessibility.GesturePoint (Gesture Point)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-accessibility-gesturepoint
fileName: js-apis-accessibility-gesturepoint
lang: en
section: "Guides and API references > API references > Application Framework > Accessibility Kit > ArkTS APIs"
updated: "2026-12-02 11:55:33"
---
# @ohos.accessibility.GesturePoint (Gesture Point)

GesturePoint represents a gesture touch point and is the basic unit that constitutes a gesture path (GesturePath).

This module is used to create touch point information for gesture paths, for use by accessibility applications to inject gestures.

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { GesturePoint } from '@kit.AccessibilityKit';
```

#### GesturePoint

Represents a gesture touch point, which is the basic unit that constitutes a GesturePath node and is used to define the touch position in the gesture trajectory for accessibility gesture injection. For details about how to use it, see [GesturePath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-accessibility-gesturepath).

**System capability:** SystemCapability.BarrierFree.Accessibility.Core

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| positionX | number | No | No | X coordinate of the touch point, in pixels (px). |
| positionY | number | No | No | Y coordinate of the touch point, in pixels (px). |

#### constructor(deprecated)

constructor(positionX: number, positionY: number)

Creates a **GesturePoint** instance based on the given X and Y coordinates.

This API is supported since API version 9 and deprecated since API version 12.

**System capability:** SystemCapability.BarrierFree.Accessibility.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| positionX | number | Yes | X coordinate of the touch point, in pixels (px). |
| positionY | number | Yes | Y coordinate of the touch point, in pixels (px). |

**Example**

```
import { GesturePoint } from '@kit.AccessibilityKit';

let gesturePoint = new GesturePoint(1, 2);
```
