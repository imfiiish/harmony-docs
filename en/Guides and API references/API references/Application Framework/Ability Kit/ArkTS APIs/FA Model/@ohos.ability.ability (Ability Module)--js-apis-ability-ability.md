---
title: "@ohos.ability.ability (Ability Module)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-ability
fileName: js-apis-ability-ability
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > FA Model"
updated: "2026-12-02 11:56:01"
---
# @ohos.ability.ability (Ability Module)

The module provides all level-2 module APIs for developers to export.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { ability } from '@kit.AbilityKit';
```

#### DataAbilityHelper

type DataAbilityHelper = _DataAbilityHelper

Defines the level-2 module DataAbilityHelper.

**System capability**: SystemCapability.Ability.AbilityRuntime.FAModel

**Model restriction**: This API can be used only in the FA model.

| Type | Description |
| --- | --- |
| [_DataAbilityHelper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-dataabilityhelper) | Level-2 module DataAbilityHelper. |

#### PacMap

type PacMap = _PacMap

Defines the level-2 module PacMap.

**System capability**: SystemCapability.Ability.AbilityRuntime.FAModel

| Type | Description |
| --- | --- |
| [_PacMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-dataabilityhelper#pacmap) | Level-2 module DataAbilityHelper. |

#### DataAbilityOperation

type DataAbilityOperation = _DataAbilityOperation

Defines the level-2 module DataAbilityOperation.

**System capability**: SystemCapability.Ability.AbilityRuntime.FAModel

**Model restriction**: This API can be used only in the FA model.

| Type | Description |
| --- | --- |
| [_DataAbilityOperation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-dataabilityoperation) | Level-2 module DataAbilityOperation. |

#### DataAbilityResult

type DataAbilityResult = _DataAbilityResult

Defines the level-2 module DataAbilityResult.

**System capability**: SystemCapability.Ability.AbilityRuntime.FAModel

**Model restriction**: This API can be used only in the FA model.

| Type | Description |
| --- | --- |
| [_DataAbilityResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-dataabilityresult) | Level-2 module DataAbilityResult. |

#### AbilityResult

type AbilityResult = _AbilityResult

Defines the level-2 module AbilityResult.

**System capability**: SystemCapability.Ability.AbilityBase

**Model restriction**: This API can be used only in the FA model.

| Type | Description |
| --- | --- |
| [_AbilityResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-abilityresult) | Level-2 module AbilityResult. |

#### ConnectOptions

type ConnectOptions = _ConnectOptions

Defines the level-2 module ConnectOptions.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the FA model.

| Type | Description |
| --- | --- |
| [_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-connectoptions) | Level-2 module ConnectOptions. |

#### StartAbilityParameter

type StartAbilityParameter = _StartAbilityParameter

Defines the level-2 module StartAbilityParameter.

**System capability**: SystemCapability.Ability.AbilityRuntime.FAModel

**Model restriction**: This API can be used only in the FA model.

| Type | Description |
| --- | --- |
| [_StartAbilityParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-startabilityparameter) | Level-2 module StartAbilityParameter. |

**Example**

```
import { ability } from '@kit.AbilityKit';

let dataAbilityHelper: ability.DataAbilityHelper;
let pacMap: ability.PacMap;
let dataAbilityOperation: ability.DataAbilityOperation;
let dataAbilityResult: ability.DataAbilityResult;
let abilityResult: ability.AbilityResult;
let connectOptions: ability.ConnectOptions;
let startAbilityParameter: ability.StartAbilityParameter;
```
