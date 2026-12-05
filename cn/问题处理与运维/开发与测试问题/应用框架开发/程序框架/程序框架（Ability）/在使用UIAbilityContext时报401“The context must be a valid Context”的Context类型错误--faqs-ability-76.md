---
title: "在使用UIAbilityContext时报401“The context must be a valid Context”的Context类型错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-76
fileName: faqs-ability-76
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:31"
---
# 在使用UIAbilityContext时报401“The context must be a valid Context”的Context类型错误

401错误表示提供的上下文类型不正确，需要使用UIAbility的上下文。获取[UIAbilityContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext)的方式如下：

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
    let uiAbilityContext = this.context;
    // ...
  }
}
```

**参考链接**

[应用上下文Context](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/application-context-stage)
