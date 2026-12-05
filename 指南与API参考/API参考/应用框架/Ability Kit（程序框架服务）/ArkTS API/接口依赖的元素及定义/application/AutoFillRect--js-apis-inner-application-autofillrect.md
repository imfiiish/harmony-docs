---
title: "AutoFillRect"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-autofillrect
fileName: js-apis-inner-application-autofillrect
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 接口依赖的元素及定义 > application"
updated: "2026-11-30 07:24:07"
---
# AutoFillRect

用于自动填充的矩形区域。

**起始版本：** 26.0.0

#### 导入模块

```
import { autoFillManager } from '@kit.AbilityKit';
```

#### AutoFillRect

**起始版本：** 26.0.0

**元服务API**：从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力**：SystemCapability.Ability.AbilityRuntime.AbilityCore

**模型约束**：此接口仅可在Stage模型下使用。

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| left | number | 否 | 否 | AutoFill表单或页面节点与页面左边界的距离，单位是px。 |
| top | number | 否 | 否 | AutoFill表单或页面节点与页面上边界的距离，单位是px。 |
| height | number | 否 | 否 | AutoFill表单或页面节点的高度，单位是px。 |
| width | number | 否 | 否 | AutoFill表单或页面节点的宽度，单位是px。 |
