---
title: "ElementName"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundle-elementname
fileName: js-apis-bundle-elementname
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 已停止维护的接口 > bundle"
updated: "2026-11-30 07:23:43"
---
# ElementName

ElementName信息，通过接口[Context.getElementName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-app-context#contextgetelementname7)获取。

本模块首批接口从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

从API version 9开始，该模块不再维护，建议使用[bundleManager-ElementName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-elementname)替代。

#### ElementName(deprecated)

从API version 7开始支持，从API version 9开始废弃，建议使用[bundleManager-ElementName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-elementname#elementname-1)替代。

ElementName信息，标识Ability的基本信息，通过接口[Context.getElementName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-app-context#contextgetelementname7)获取。

**系统能力：** SystemCapability.BundleManager.BundleFramework

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| deviceId | string | 否 | 是 | 设备id值。 |
| bundleName | string | 否 | 否 | 应用Bundle的名称。 |
| abilityName | string | 否 | 否 | Ability的名称。 |
| uri | string | 否 | 是 | 资源标识符。 |
| shortName | string | 否 | 是 | Ability的短名称。 |
