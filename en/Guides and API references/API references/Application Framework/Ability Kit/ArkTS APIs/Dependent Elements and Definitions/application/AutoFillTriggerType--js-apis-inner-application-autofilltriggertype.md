---
title: "AutoFillTriggerType"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofilltriggertype
fileName: js-apis-inner-application-autofilltriggertype
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:18"
---
# AutoFillTriggerType

Enumerates the trigger types of the auto-fill service. Different trigger modes of the auto-fill service are selected through user gestures.

**Since**: 26.0.0

#### Modules to Import

```
import { autoFillManager } from '@kit.AbilityKit';
```

#### AutoFillTriggerType

Enumerates the trigger types of the auto-fill service. Three trigger modes are defined: AUTO_REQUEST, MANUAL_REQUEST, and PASTE_REQUEST. AutoFillTriggerType is the enum type of [FillRequest.triggerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofillrequest#fillrequest).

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.Ability.AbilityRuntime.AbilityCore

**Model restriction:** This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| AUTO_REQUEST | 0 | The auto-fill service is triggered automatically after a [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component gains focus. |
| MANUAL_REQUEST | 1 | The auto-fill service is triggered manually. You can touch and hold any input component to display the secondary menu, and select auto-fill to trigger the auto-fill service. |
| PASTE_REQUEST | 2 | The auto-fill service is triggered by paste. It is triggered only when you touch and hold a username or password in the password vault to copy it securely, and then touch and hold any input component to display the secondary menu and select paste. |
