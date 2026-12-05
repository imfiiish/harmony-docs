---
title: "AbilityResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-abilityresult
fileName: js-apis-inner-ability-abilityresult
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > ability"
updated: "2026-12-02 11:59:12"
---
# AbilityResult

The module defines the result code and data returned to the caller when a started UIAbility is terminated.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

[Stage model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#stage-model):

```
import { common } from '@kit.AbilityKit';
```

[FA model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#fa-model):

```
import ability from '@ohos.ability.ability';
```

#### How to Use

In the stage model, you can use [startAbilityForResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startabilityforresult) to obtain the AbilityResult object returned when the started UIAbility is terminated by calling [terminateSelfWithResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#terminateselfwithresult).

In the FA model, you can use [startAbilityForResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-featureability#featureabilitystartabilityforresult7) to obtain the AbilityResult object returned after the started UIAbility is terminated by calling [terminateSelfWithResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-featureability#featureabilityterminateselfwithresult7).

#### Attributes

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityBase

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| resultCode | number | No | No | Result code returned by the target party to the caller after the UIAbility of the target party is started and then terminated. - In normal cases, the result code sent by the target party is returned. - In abnormal cases, the value **-1** is returned. |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | No | Yes | Data returned after the started UIAbility is terminated. |
