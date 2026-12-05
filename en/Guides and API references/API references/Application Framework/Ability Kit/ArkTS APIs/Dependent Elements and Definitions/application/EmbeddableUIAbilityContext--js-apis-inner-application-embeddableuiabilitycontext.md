---
title: "EmbeddableUIAbilityContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-embeddableuiabilitycontext
fileName: js-apis-inner-application-embeddableuiabilitycontext
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:20"
---
# EmbeddableUIAbilityContext

EmbeddableUIAbilityContext provides the context environment for the [EmbeddableUIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddableuiability). It inherits from [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext).

When an EmbeddableUIAbility component is instantiated, the system automatically creates the corresponding EmbeddableUIAbilityContext.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- The APIs of this module must be used in the main thread, but not in child threads such as Worker and TaskPool.

#### Modules to Import

```
import { common } from '@kit.AbilityKit';
```

#### EmbeddableUIAbilityContext

Through the EmbeddableUIAbilityContext, you can obtain the EmbeddableUIAbility-related configuration and APIs for operating EmbeddableUIAbility and ServiceExtensionAbility components. For example, you can use the APIs to start an EmbeddableUIAbility, terminate an EmbeddableUIAbility to which the EmbeddableUIAbilityContext belongs, and start, terminate, connect to, or disconnect from a ServiceExtensionAbility.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Atomic service API**: This API can be used in atomic services since API version 12.
