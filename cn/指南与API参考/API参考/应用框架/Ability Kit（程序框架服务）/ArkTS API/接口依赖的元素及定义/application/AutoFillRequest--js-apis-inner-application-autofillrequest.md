---
title: "AutoFillRequest"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-autofillrequest
fileName: js-apis-inner-application-autofillrequest
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 接口依赖的元素及定义 > application"
updated: "2026-11-30 07:24:08"
---
# AutoFillRequest

本模块提供自动填充与自动保存场景下的页面请求数据，以及自动填充失败时的返回结果。

**起始版本：** 26.0.0

#### 导入模块

```
import { autoFillManager } from '@kit.AbilityKit';
```

#### FillRequest

自动填充请求信息。

**起始版本：** 26.0.0

**元服务API**：从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力**：SystemCapability.Ability.AbilityRuntime.AbilityCore

**模型约束**：此接口仅可在Stage模型下使用。

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| type | [AutoFillType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-autofilltype) | 否 | 否 | 自动填充类型。 |
| viewData | [ViewData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-viewdata) | 否 | 否 | 页面数据。 |
| triggerType | [AutoFillTriggerType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-autofilltriggertype) | 否 | 是 | 自动填充服务的拉起类型。 |

#### SaveRequest

自动保存请求信息。

**起始版本：** 26.0.0

**元服务API**：从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力**：SystemCapability.Ability.AbilityRuntime.AbilityCore

**模型约束**：此接口仅可在Stage模型下使用。

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| viewData | [ViewData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-viewdata) | 否 | 否 | 页面数据。 |

#### FillFailureResult

自动填充失败结果。

**起始版本：** 26.0.0

**元服务API**：从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力**：SystemCapability.Ability.AbilityRuntime.AbilityCore

**模型约束**：此接口仅可在Stage模型下使用。

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| errCode | number | 否 | 否 | 错误码。 |
