---
title: "ContinuationExtraParams"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationextraparams
fileName: js-apis-continuation-continuationextraparams
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > Stage模型能力的接口 > continuation"
updated: "2026-11-30 07:22:42"
---
# ContinuationExtraParams

流转管理入口中设备选择模块所需的过滤参数，可以作为[startContinuationDeviceManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationmanager#continuationmanagerstartcontinuationdevicemanagerdeprecated)的入参。

本模块首批接口从API version 8开始支持，从API version 22开始废弃，建议使用[分布式设备管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager)替代。

本模块接口仅可在Stage模型下使用。

#### ContinuationExtraParams(deprecated)

表示流转管理入口中设备选择模块所需的过滤参数。

从API version 22开始废弃，建议使用[devicebasicinfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo)代替。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**模型约束**：此接口仅可在Stage模型下使用。

**系统能力**：以下各项对应的系统能力均为SystemCapability.Ability.DistributedAbilityManager

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| deviceType | Array<string> | 否 | 是 | 表示设备类型。 |
| targetBundle | string | 否 | 是 | 表示目标Bundle名称。 |
| description | string | 否 | 是 | 表示设备过滤的描述。 |
| filter | any | 否 | 是 | 表示设备过滤的参数。 |
| continuationMode | [continuationManager.ContinuationMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationmanager#continuationmodedeprecated) | 否 | 是 | 表示协同的模式。 |
| authInfo | Record<string, Object> | 否 | 是 | 表示认证的信息。 |
