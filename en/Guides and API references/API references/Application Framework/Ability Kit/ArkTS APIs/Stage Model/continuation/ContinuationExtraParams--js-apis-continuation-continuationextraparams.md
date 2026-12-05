---
title: "ContinuationExtraParams"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationextraparams
fileName: js-apis-continuation-continuationextraparams
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model > continuation"
updated: "2026-12-02 11:59:12"
---
# ContinuationExtraParams

The ContinuationExtraParams module provides the filter parameters required by the device selection module in the continuation management entry. These filter parameters can be used as an input parameter of [startContinuationDeviceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationmanager#continuationmanagerstartcontinuationdevicemanagerdeprecated).

The initial APIs of this module have been supported since API version 8 and deprecated since API version 22. You are advised to use the APIs in [Distributed Device Management](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributeddevicemanager) instead.

The APIs of this module can be used only in the stage model.

#### ContinuationExtraParams(deprecated)

Describes the extra parameters required by the device selection module in the continuation management entry.

This API has been deprecated since API version 22. You are advised to use [devicebasicinfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.DistributedAbilityManager

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| deviceType | Array<string> | No | Yes | Device type. |
| targetBundle | string | No | Yes | Name of the target bundle. |
| description | string | No | Yes | Device filtering description. |
| filter | any | No | Yes | Device filtering parameter. |
| continuationMode | [continuationManager.ContinuationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationmanager#continuationmodedeprecated) | No | Yes | Continuation mode. |
| authInfo | Record<string, Object> | No | Yes | Authentication information. |
