---
title: "WantAgentInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-wantagent-wantagentinfo
fileName: js-apis-inner-wantagent-wantagentinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > wantAgent"
updated: "2026-12-02 11:59:22"
---
# WantAgentInfo

The module defines the information required for triggering the WantAgent.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { wantAgent as abilityWantAgent } from '@kit.AbilityKit';
```

#### WantAgentInfo

Defines the information required for triggering a WantAgent object. The information can be used as an input parameter in [getWantAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#wantagentgetwantagent) to obtain a specified WantAgent object.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| wants | Array<[Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want)> | No | No | Array of all Want objects. Currently, only one Want is supported. The array is reserved for future capability expansion. If multiple values are passed in, only the first member in the array is used. **Atomic service API**: This API can be used in atomic services since API version 12. |
| operationType(deprecated) | [wantAgent.OperationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wantagent#operationtype) | No | Yes | Operation type. This attribute is supported since API version 7 and deprecated since API version 11. You are advised to use actionType11+ instead. **Atomic service API**: This API can be used in atomic services since API version 12. |
| actionType11+ | [abilityWantAgent.OperationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#operationtype) | No | Yes | Operation type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| requestCode | number | No | No | Custom request code, which is used to identify the operation to execute. **Atomic service API**: This API can be used in atomic services since API version 12. |
| wantAgentFlags(deprecated) | Array<[wantAgent.WantAgentFlags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wantagent#wantagentflags)> | No | Yes | Array of flags for using the WantAgent object. This attribute is supported since API version 7 and deprecated since API version 11. You are advised to use actionFlags11+ instead. **Atomic service API**: This API can be used in atomic services since API version 12. |
| actionFlags11+ | Array<[abilityWantAgent.WantAgentFlags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#wantagentflags)> | No | Yes | Array of flags for using the WantAgent object. **Atomic service API**: This API can be used in atomic services since API version 12. |
| extraInfo | { [key: string]: any } | No | Yes | Extra information. **Atomic service API**: This API can be used in atomic services since API version 12. |
| extraInfos11+ | Record<string, Object> | No | Yes | Extra information. You are advised to use this property to replace **extraInfo**. When this property is set, **extraInfo** does not take effect. **Atomic service API**: This API can be used in atomic services since API version 12. |
