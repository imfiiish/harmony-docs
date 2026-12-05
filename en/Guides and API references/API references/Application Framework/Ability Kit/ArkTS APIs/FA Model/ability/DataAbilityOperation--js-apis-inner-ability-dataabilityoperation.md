---
title: "DataAbilityOperation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-dataabilityoperation
fileName: js-apis-inner-ability-dataabilityoperation
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > FA Model > ability"
updated: "2026-12-02 11:59:12"
---
# DataAbilityOperation

The module defines the operation on DataAbilities. It can be used as an input parameter of [executeBatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-dataabilityhelper#dataabilityhelperexecutebatch) to specify the database operation information.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the FA model.

#### Modules to Import

```
import ability from '@ohos.ability.ability';
```

#### Attributes

**System capability**: SystemCapability.Ability.AbilityRuntime.FAModel

| Name | Template | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the DataAbility. Example: 'dataability:///com.example.xxx.xxxx'. |
| type | [featureAbility.DataAbilityOperationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-featureability#dataabilityoperationtype7) | No | No | Operation type. |
| valuesBucket | [rdb.ValuesBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-t#valuesbucket) | No | Yes | Data value to set. |
| valueBackReferences | [rdb.ValuesBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-t#valuesbucket) | No | Yes | ValuesBucket object that contains a set of key-value pairs. |
| predicates | [dataAbility.DataAbilityPredicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-ability#dataabilitypredicates) | No | Yes | Predicates to set. If no predicate is set, all data records are displayed. |
| predicatesBackReferences | Map<number, number> | No | Yes | Back references of the predicates. |
| interrupted | boolean | No | Yes | Whether batch operations can be interrupted. **true** if batch operations can be interrupted, **false** otherwise. |
| expectedCount | number | No | Yes | Expected number of rows to be updated or deleted. |
