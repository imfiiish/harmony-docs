---
title: "ContinuationResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationresult
fileName: js-apis-continuation-continuationresult
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model > continuation"
updated: "2026-12-02 11:59:21"
---
# ContinuationResult

The ContinuationResult module describes the device information returned by the continuation management entry.

The initial APIs of this module have been supported since API version 8 and deprecated since API version 22. You are advised to use the APIs in [Distributed Device Management](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributeddevicemanager) instead.

#### ContinuationResult(deprecated)

Describes the device information returned by the continuation management entry after [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationmanager#continuationmanagerondeviceselecteddeprecated) is called.

This API has been deprecated since API version 22. You are advised to use [devicebasicinfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.DistributedAbilityManager

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | string | No | No | Device ID. |
| type | string | No | No | Device type. |
| name | string | No | No | Device name. |
