---
title: "AbilityDelegatorArgs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegatorargs
fileName: js-apis-inner-application-abilitydelegatorargs
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Test Kit > ArkTS API > Dependent Elements and Definitions"
updated: "2026-12-02 12:02:20"
---
# AbilityDelegatorArgs

**AbilityDelegatorArgs** encapsulates and provides test case parameters, which are obtained by calling [getArguments](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitydelegatorregistry#abilitydelegatorregistrygetarguments) in **AbilityDelegatorRegistry**. The parameters include key test parameters such as **bundleName**, **parameters**, and **testCaseNames**. This module provides a standard way to access parameters for test scripts.

This module is applicable to scenarios where test parameters need to be obtained for condition judgment or test environment configuration during unit test script writing. Note that the APIs of this module can be used only in the test framework and should not be called in formal service code.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in [JsUnit User Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines).

#### Modules to Import

```
import { abilityDelegatorRegistry } from '@kit.TestKit';
```

#### AbilityDelegatorArgs

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| bundleName | string | No | No | Bundle name of the application to test. |
| parameters | Record<string, string> | No | No | Parameters of the unit test that is started currently. |
| testCaseNames | string | No | No | Test case name. |
| testRunnerClassName | string | No | No | Names of the test case executors. |

**Example**

```
// Import the test registration module.
import { abilityDelegatorRegistry } from '@kit.TestKit';

// Obtain the AbilityDelegatorArgs object through AbilityDelegatorRegistry.
let args: abilityDelegatorRegistry.AbilityDelegatorArgs = abilityDelegatorRegistry.getArguments();
```
