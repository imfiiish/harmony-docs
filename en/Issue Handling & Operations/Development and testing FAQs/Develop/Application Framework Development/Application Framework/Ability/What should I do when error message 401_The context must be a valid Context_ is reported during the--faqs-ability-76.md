---
title: "What should I do when error message 401'The context must be a valid Context' is reported during the use of UIAbilityContext?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-76
fileName: faqs-ability-76
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:59"
---
# What should I do when error message 401"The context must be a valid Context" is reported during the use of UIAbilityContext?

Error code 401 indicates that the provided context type is incorrect. You need to use the context of the UIAbility. To obtain [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), use the code snippet below:

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
    let uiAbilityContext = this.context;
    // ...
  }
}
```

**Reference**

[Context (Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage)
