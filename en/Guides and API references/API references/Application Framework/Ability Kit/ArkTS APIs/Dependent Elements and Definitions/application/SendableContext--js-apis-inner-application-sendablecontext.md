---
title: "SendableContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-sendablecontext
fileName: js-apis-inner-application-sendablecontext
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:26"
---
# SendableContext

SendableContext complies with the [Sendable protocol](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#sendable-protocol) and inherits from [lang.ISendable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkts-lang#isendable).

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { sendableContextManager } from '@kit.AbilityKit';
```

#### SendableContext

SendableContext, which complies with the [Sendable protocol](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#sendable-protocol), can be converted to a Context object to implement data transmission between concurrent ArkTS instances (including the main thread and the worker thread of TaskPool or Worker).

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Atomic service API**: This API can be used in atomic services since API version 12.
