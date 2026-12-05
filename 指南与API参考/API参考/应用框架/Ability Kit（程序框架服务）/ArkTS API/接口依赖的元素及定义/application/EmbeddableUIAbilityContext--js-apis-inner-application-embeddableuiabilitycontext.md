---
title: "EmbeddableUIAbilityContext"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-embeddableuiabilitycontext
fileName: js-apis-inner-application-embeddableuiabilitycontext
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 接口依赖的元素及定义 > application"
updated: "2026-11-30 07:24:12"
---
# EmbeddableUIAbilityContext

EmbeddableUIAbilityContext是[EmbeddableUIAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-embeddableuiability)组件的上下文，继承自[UIAbilityContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext)。

每个EmbeddableUIAbility组件实例化时，系统都会自动创建对应的EmbeddableUIAbilityContext。

- 本模块首批接口从API version 12开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
- 本模块接口仅可在Stage模型下使用。
- 本模块接口需要在主线程中使用，不要在Worker、TaskPool等子线程中使用。

#### 导入模块

```
import { common } from '@kit.AbilityKit';
```

#### EmbeddableUIAbilityContext

开发者可以通过EmbeddableUIAbilityContext获取EmbeddableUIAbility的相关配置信息以及操作EmbeddableUIAbility和ServiceExtensionAbility的方法，如启动EmbeddableUIAbility，停止当前EmbeddableUIAbilityContext所属的EmbeddableUIAbility，启动、停止、连接、断开连接ServiceExtensionAbility等。

**系统能力**：SystemCapability.Ability.AbilityRuntime.Core

**元服务API**：从API version 12开始，该接口支持在元服务中使用。
