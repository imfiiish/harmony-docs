---
title: "AutoFillType"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-autofilltype
fileName: js-apis-inner-application-autofilltype
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 接口依赖的元素及定义 > application"
updated: "2026-11-30 07:24:09"
---
# AutoFillType

表示提供自动填充类型的枚举。

**起始版本：** 26.0.0

#### 导入模块

```
import { autoFillManager } from '@kit.AbilityKit';
```

#### AutoFillType

**起始版本：** 26.0.0

**元服务API**：从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力**：SystemCapability.Ability.AbilityRuntime.AbilityCore

**模型约束**：此接口仅可在Stage模型下使用。

| 名称 | 值 | 说明 |
| --- | --- | --- |
| UNSPECIFIED | 0 | 未定义的类型。 |
| PASSWORD | 1 | 密码类型。 |
| USER_NAME | 2 | 用户名类型。 |
| NEW_PASSWORD | 3 | 新密码类型。 |
