---
title: "@ohos.multimodalInput.gestureEvent (Gesture Event)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-multimodalinput-gestureevent
fileName: js-apis-multimodalinput-gestureevent
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > ArkTS APIs"
updated: "2026-12-02 12:01:51"
---
# @ohos.multimodalInput.gestureEvent (Gesture Event)

The **gestureEvent** module provides APIs for gesture events reported by devices.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { Rotate, Pinch, ThreeFingersSwipe, FourFingersSwipe, ThreeFingersTap, ActionType } from '@kit.InputKit';
```

#### Pinch

Defines a pinch event.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [ActionType](#actiontype) | No | No | Gesture Event type, including gesture cancel, gesture start, gesture update, and gesture end. |
| scale | number | No | No | Pinch scale factor. The value is greater than or equal to 0. |

#### Rotate11+

Defines a rotation gesture event.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [ActionType](#actiontype) | No | No | Gesture event type, for example, gesture start, gesture update, or gesture end. |
| angle | number | No | No | Rotation angle, in degrees. |

#### ThreeFingersSwipe

Defines a three-finger swipe gesture event.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [ActionType](#actiontype) | No | No | Gesture event type, for example, gesture start, gesture update, or gesture end. |
| x | number | No | No | X coordinate, in px. |
| y | number | No | No | Y coordinate, in px. |

#### FourFingersSwipe

Defines a four-finger swipe gesture event.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [ActionType](#actiontype) | No | No | Gesture event type, for example, gesture start, gesture update, or gesture end. |
| x | number | No | No | X coordinate, in px. |
| y | number | No | No | Y coordinate, in px. |

#### ThreeFingersTap11+

Defines a three-finger tap gesture event.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [ActionType](#actiontype) | No | No | Gesture event type, for example, gesture start, gesture update, or gesture end. |

#### ActionType

Enumerates gesture event types.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Value | Description |
| --- | --- | --- |
| CANCEL | 0 | Canceled. |
| BEGIN | 1 | Started. |
| UPDATE | 2 | Updated. |
| END | 3 | Ended. |
