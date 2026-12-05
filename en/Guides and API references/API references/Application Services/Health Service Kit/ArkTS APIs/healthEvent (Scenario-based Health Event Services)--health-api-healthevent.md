---
title: "healthEvent (Scenario-based Health Event Services)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthevent
fileName: health-api-healthevent
lang: en
section: "Guides and API references > API references > Application Services > Health Service Kit > ArkTS APIs"
updated: "2026-12-02 11:55:03"
---
# healthEvent (Scenario-based Health Event Services)

This module provides scenario-based health event services.

**Since:** 26.0.1

#### Modules to Import

```
import { healthService } from '@kit.HealthServiceKit';
```

This module is a submodule of **healthService** and needs to be used in **healthService.healthEvent** mode.

#### HealthEvent

Health event type.

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

| **Name** | **Type** | Optional | **Description** |
| --- | --- | --- | --- |
| eventId | number | No | Health event ID. |
| eventName | string | Yes | Health event name. If this parameter is not set, it is empty by default. |

#### Constants

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

| **Name** | **Type** | **Read-Only** | **Description** |
| --- | --- | --- | --- |
| sos | [HealthEvent](#healthevent) | Yes | SOS event. |
| sleep | [HealthEvent](#healthevent) | Yes | Sleep status event. |
| heartRate | [HealthEvent](#healthevent) | Yes | High/low heart rate alert event. |
| bloodOxygen | [HealthEvent](#healthevent) | Yes | Low SpO2 alert event. |
| fallDetect | [HealthEvent](#healthevent) | Yes | Fall detection event. |
| highlandCare | [HealthEvent](#healthevent) | Yes | High altitude monitoring event. |

#### SubscribeOptions

Subscription options.

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

| **Name** | **Type** | Optional | **Description** |
| --- | --- | --- | --- |
| abilityName | string | Yes | Ability name of the subscription receiver. The default value is **HealthEventAbility**. |

#### EventSource

Health event source.

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

| **Name** | **Type** | Optional | **Description** |
| --- | --- | --- | --- |
| deviceName | string | No | Name of the device from which the health event is sourced. |

#### EventData

Health event data.

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

| **Name** | **Type** | Optional | **Description** |
| --- | --- | --- | --- |
| eventType | [HealthEvent](#healthevent) | No | Health event type. |
| eventSource | [EventSource](#eventsource) | No | Health event source. |
| eventTime | number | No | Health event time. The value is a Unix timestamp, in milliseconds. |
| extraData | Map<string, object> | Yes | Additional data of a health event. If this parameter is not set, it is empty by default. |

#### HealthEventExtensionAbility

Health event receiver, which is inherited from [DistributedExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributedextensionability).

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

#### onHealthEvent

onHealthEvent(eventData: EventData): AbilityConstant.CollaborateResult

Receives health event data.

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| eventData | [EventData](#eventdata) | Yes | Health event data. |

**Returns**

| Type | Description |
| --- | --- |
| [AbilityConstant.CollaborateResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilityconstant#collaborateresult18) | App collaboration status. |

#### healthEvent.onEvent

onEvent(eventList: HealthEvent[], option?: SubscribeOptions): Promise<void>

Subscribes to health events. This API uses a promise to return the result.

Before calling this API, call [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) to perform initialization.

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| eventList | [HealthEvent](#healthevent)[] | Yes | Health event list. |
| option | [SubscribeOptions](#subscribeoptions) | No | Subscription options. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Health Service Kit ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice).

| ID | Error Message |
| --- | --- |
| [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice#health-service-kit-call-failure-with-error-code-201) | Permission verification failed. |
| [1009100001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice#section1009100001-unsupported-event-type) | Unsupported event types. |
| [1009104999](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice#section1009104999-universal-error-code) | System internal error. |

**Example:**

```
import { healthService } from '@kit.HealthServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

try {
  await healthService.healthEvent.onEvent([healthService.healthEvent.sos]);
  hilog.info(0x0000, 'testTag', 'Succeeded in subscribing health event');
} catch (err) {
  hilog.error(0x0000, 'testTag', `Failed to subscribe health event. Code: ${err.code}, message: ${err.message}`);
}
```

#### healthEvent.offEvent

offEvent(eventList: HealthEvent[]): Promise<void>

Unsubscribes from health events. This API uses a promise to return the result.

Before calling this API, call [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) to perform initialization.

**System capability:** SystemCapability.Health.HealthService

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| eventList | [HealthEvent](#healthevent)[] | Yes | Health event list. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Health Service Kit ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice).

| ID | Error Message |
| --- | --- |
| [1009104999](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice#section1009104999-universal-error-code) | System internal error. |

**Example:**

```
import { healthService } from '@kit.HealthServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

try {
  await healthService.healthEvent.offEvent([healthService.healthEvent.sos]);
  hilog.info(0x0000, 'testTag', 'Succeeded in unsubscribing health event');
} catch (err) {
  hilog.error(0x0000, 'testTag', `Failed to unsubscribe health event. Code: ${err.code}, message: ${err.message}`);
}
```
