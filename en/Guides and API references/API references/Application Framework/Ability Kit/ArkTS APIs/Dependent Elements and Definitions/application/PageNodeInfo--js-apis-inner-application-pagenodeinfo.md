---
title: "PageNodeInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-pagenodeinfo
fileName: js-apis-inner-application-pagenodeinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:21"
---
# PageNodeInfo

Page node information used for auto-fill.

**Since**: 26.0.0

#### PageNodeInfo

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Ability.AbilityRuntime.AbilityCore

**Model restriction**: This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | number | No | No | ID of the page node. |
| autoFillType | [AutoFillType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofilltype) | No | No | Auto-fill type of the page node. |
| value | string | No | No | Value of the page node. |
| placeholder | string | No | Yes | Placeholder of the page node. |
| rect | [AutoFillRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-autofillrect) | No | No | Coordinate and size information of the current node. |
| isFocus | boolean | No | No | Whether the current node is focused. The value true means the current node is focused, and false means the opposite. |
