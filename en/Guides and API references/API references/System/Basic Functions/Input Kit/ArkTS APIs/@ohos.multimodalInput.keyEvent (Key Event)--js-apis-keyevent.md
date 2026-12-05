---
title: "@ohos.multimodalInput.keyEvent (Key Event)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-keyevent
fileName: js-apis-keyevent
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > ArkTS APIs"
updated: "2026-12-02 12:01:42"
---
# @ohos.multimodalInput.keyEvent (Key Event)

The **keyEvent** module provides key events reported by a device. It is inherited from [InputEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputevent).

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { Action, Key, KeyEvent } from '@kit.InputKit';
```

#### Action

Key event type.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Value | Description |
| --- | --- | --- |
| CANCEL | 0 | Cancellation of a key action. |
| DOWN | 1 | Key press. |
| UP | 2 | Key release. |

#### Key

Defines a key.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| code | [KeyCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-keycode#keycode) | No | No | Key code. |
| pressedTime | number | No | No | Time when the key is pressed, in microseconds (μs) since the system starts. |
| deviceId | number | No | No | Unique ID of the input device. If a physical device is repeatedly reinstalled or restarted, its ID may change. |

#### KeyEvent

Key event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| action | [Action](#action) | No | No | Key event type. |
| key | [Key](#key) | No | No | Defines a key. |
| unicodeChar | number | No | No | Unicode character corresponding to the key. |
| keys | [Key](#key)[] | No | No | List of keys that are currently in the pressed state. |
| ctrlKey | boolean | No | No | Whether ctrlKey is being pressed. The value **true** indicates that the key is pressed, and the value **false** indicates the opposite. |
| altKey | boolean | No | No | Whether altKey is being pressed. The value **true** indicates that the key is pressed, and the value **false** indicates the opposite. |
| shiftKey | boolean | No | No | Whether shiftKey is being pressed. The value **true** indicates that the key is pressed, and the value **false** indicates the opposite. |
| logoKey | boolean | No | No | Whether logoKey is being pressed. The value **true** indicates that the key is pressed, and the value **false** indicates the opposite. |
| fnKey | boolean | No | No | Whether fnKey is being pressed. The value **true** indicates that the key is pressed, and the value **false** indicates the opposite. |
| capsLock | boolean | No | No | Whether capsLock is enabled. The value **true** indicates that capsLock is enabled, and the value **false** indicates the opposite. |
| numLock | boolean | No | No | Whether numLock is enabled. The value **true** indicates that numLock is enabled, and the value **false** indicates the opposite. |
| scrollLock | boolean | No | No | Whether scrollLock is enabled. The value **true** indicates that scrollLock is enabled, and the value **false** indicates the opposite. |
