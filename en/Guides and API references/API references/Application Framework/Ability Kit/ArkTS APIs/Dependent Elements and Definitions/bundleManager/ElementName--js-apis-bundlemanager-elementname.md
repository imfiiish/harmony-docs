---
title: "ElementName"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname
fileName: js-apis-bundlemanager-elementname
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > bundleManager"
updated: "2026-12-02 11:59:49"
---
# ElementName

A structured identifier for an application component, containing fields such as **bundleName**, **moduleName**, and **abilityName**. It is usually used in [AbilityRunningInfo.ability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilityrunninginfo) for component launch information and in the [connectOptions.onConnect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-connectoptions#onconnect) callback for component connection.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { bundleManager } from '@kit.AbilityKit';
```

#### ElementName

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.BundleManager.BundleFramework.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| deviceId | string | No | Yes | Device ID. |
| bundleName | string | No | No | Bundle name. |
| abilityName | string | No | No | Name of the ability. |
| uri | string | No | Yes | Resource ID. |
| shortName | string | No | Yes | Short name of the ability. It is a string starting with a period (.). |
| moduleName | string | No | Yes | Module name of the HAP file to which the ability belongs. |
