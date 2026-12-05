---
title: "AbilityBase"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilitybase
fileName: capi-abilitybase
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Modules"
updated: "2026-12-02 11:56:22"
---
# AbilityBase

#### Overview

As the basic definition module of Ability Kit, AbilityBase provides definitions and APIs for [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-want-h), which can be used to transfer information between application components.

**System capability**: SystemCapability.Ability.AbilityBase

**Since**: 15

#### Files

| Name | Description |
| --- | --- |
| [ability_base_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-base-common-h) | Declares the error codes defined by AbilityBase. |
| [want.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-want-h) | Want is a carrier for information transfer between objects and can be used for information transfer between application components. One use case of Want is as a parameter for startAbility, which contains the specified launch target and the related data to be carried at launch. For example, the bundleName and abilityName fields indicate the Bundle name of the application where the target Ability resides and the Ability name within the corresponding package, respectively. When Ability A needs to launch Ability B and pass some data, Want can be used as a carrier to pass the data to Ability B. |
