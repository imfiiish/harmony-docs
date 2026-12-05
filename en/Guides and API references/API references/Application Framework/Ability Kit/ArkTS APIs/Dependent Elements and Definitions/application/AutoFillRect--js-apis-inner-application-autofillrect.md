---
title: "AutoFillRect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofillrect
fileName: js-apis-inner-application-autofillrect
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:16"
---
# AutoFillRect

Rectangular area used for auto-fill.

**Since**: 26.0.0

#### Modules to Import

```
import { autoFillManager } from '@kit.AbilityKit';
```

#### AutoFillRect

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.Ability.AbilityRuntime.AbilityCore

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Distance between the AutoFill form or page node and the left edge of the page, in px. |
| top | number | No | No | Distance between the AutoFill form or page node and the top edge of the page, in px. |
| height | number | No | No | Height of the AutoFill form or page node, in px. |
| width | number | No | No | Width of the AutoFill form or page node, in px. |
