---
title: "AutoFillRequest"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofillrequest
fileName: js-apis-inner-application-autofillrequest
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:17"
---
# AutoFillRequest

This module provides the page data in auto-fill and auto-save scenarios, as well as the result returned when auto-fill fails.

**Since**: 26.0.0

#### Modules to Import

```
import { autoFillManager } from '@kit.AbilityKit';
```

#### FillRequest

Auto-fill request information.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.Ability.AbilityRuntime.AbilityCore

**Model restriction**: This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [AutoFillType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofilltype) | No | No | Auto-fill type. |
| viewData | [ViewData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-viewdata) | No | No | Page data. |
| triggerType | [AutoFillTriggerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofilltriggertype) | No | Yes | Trigger type of the auto-fill service. |

#### SaveRequest

Auto-save request information.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.Ability.AbilityRuntime.AbilityCore

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| viewData | [ViewData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-viewdata) | No | No | Page data. |

#### FillFailureResult

Auto-fill failure result.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.Ability.AbilityRuntime.AbilityCore

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| errCode | number | No | No | Error code. |
