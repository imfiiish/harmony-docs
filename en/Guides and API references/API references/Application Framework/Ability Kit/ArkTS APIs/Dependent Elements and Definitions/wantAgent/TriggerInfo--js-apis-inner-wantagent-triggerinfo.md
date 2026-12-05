---
title: "TriggerInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-wantagent-triggerinfo
fileName: js-apis-inner-wantagent-triggerinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > wantAgent"
updated: "2026-12-02 11:59:13"
---
# TriggerInfo

The module defines the information required for triggering the WantAgent. The information is used as an input parameter of [trigger](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#wantagenttrigger).

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { wantAgent } from '@kit.AbilityKit';
```

#### Properties

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| code | number | No | No | Common event code. This field is valid only when [OperationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#operationtype) of the WantAgent instance is **'SEND_COMMON_EVENT'**. The meaning of this field is the same as that of the **code** field set in [CommonEventPublishData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventpublishdata#properties) when the publisher uses [commonEventManager.publish](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerpublish-1) to publish common events. |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | No | Yes | Carrier for information transfer between objects (application components). |
| permission | string | No | Yes | Permission required for a subscriber to receive the common event. This field is valid only when [OperationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#operationtype) of the WantAgent instance is **'SEND_COMMON_EVENT'**. |
| extraInfo | { [key: string]: any } | No | Yes | Extra information. |
| extraInfos11+ | Record<string, Object> | No | Yes | Extra information. You are advised to use this property to replace **extraInfo**. When this property is set, **extraInfo** does not take effect. |
