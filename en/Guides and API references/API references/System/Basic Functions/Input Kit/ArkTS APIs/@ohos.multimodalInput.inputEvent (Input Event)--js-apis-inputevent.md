---
title: "@ohos.multimodalInput.inputEvent (Input Event)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputevent
fileName: js-apis-inputevent
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > ArkTS APIs"
updated: "2026-12-02 12:01:07"
---
# @ohos.multimodalInput.inputEvent (Input Event)

The **inputEvent** module provides the basic events reported by the device.

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { InputEvent } from '@kit.InputKit';
```

#### InputEvent

Represents an input event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | number | No | No | Enumerates event IDs. |
| deviceId | number | No | No | Unique ID of the input device. If a physical device is repeatedly reinstalled or restarted, its ID may change. |
| actionTime | number | No | No | Time when an input event is reported, in microseconds (μs) since the system starts. |
| screenId | number | No | No | Target screen ID. |
| windowId | number | No | No | Target window ID. |
