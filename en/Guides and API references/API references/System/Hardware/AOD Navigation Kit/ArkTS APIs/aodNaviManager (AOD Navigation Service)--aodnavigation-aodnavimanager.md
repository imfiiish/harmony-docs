---
title: "aodNaviManager (AOD Navigation Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/aodnavigation-aodnavimanager
fileName: aodnavigation-aodnavimanager
lang: en
section: "Guides and API references > API references > System > Hardware > AOD Navigation Kit > ArkTS APIs"
updated: "2026-12-02 12:01:01"
---
# aodNaviManager (AOD Navigation Service)

This module provides basic capabilities of AOD Navigation Kit, including checking whether a device supports AOD navigation, checking the AOD navigation switch status, obtaining the extended capability set of AOD navigation, initializing AOD navigation configurations, setting planned routes, updating AOD navigation view data, and synchronizing data.

**Since:** 26.0.0

#### Modules to Import

```
import { aodNaviManager } from '@kit.AODNavigationKit';
```

#### aodNaviManager.isAodNaviSupported

isAodNaviSupported(): boolean

Checks whether the device supports AOD navigation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| boolean | Indicates whether the device supports AOD navigation. The value **true** indicates that the feature is supported, and **false** indicates that the feature is not supported. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 1028300001 | AOD navigation service initialization failed. |

**Example:**

```
import { abilityAccessCtrl, common } from '@kit.AbilityKit';
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

let supported: boolean = aodNaviManager.isAodNaviSupported();
hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in checking whether AOD navigation is supported, supported: %{public}s', supported);
```

#### aodNaviManager.isAodNaviSwitchEnabled

isAodNaviSwitchEnabled(): Promise<boolean>

Checks whether AOD navigation is enabled. This API uses a promise to return the result. Your app can integrate the AOD navigation feature only after the switch is turned on in settings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the AOD navigation switch is enabled, and **false** indicates that it is disabled. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

aodNaviManager.isAodNaviSwitchEnabled().then((enabled: boolean) => {
  hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in checking whether AOD navigation switch is enabled, enabled: %{public}s', enabled);
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'aodNavigationSample', 'Failed to check whether AOD navigation switch is enabled: %{public}d %{public}s', err.code, err.message);
});
```

#### aodNaviManager.getAodNaviExtendCapabilities

getAodNaviExtendCapabilities(): AodNaviExtendDataType[]

Obtains the extended capability set of the AOD navigation service. The supported extended capabilities may vary by device. This API can be used to check the supported capabilities.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| [AodNaviExtendDataType](#aodnaviextenddatatype)[] | List of supported extended data types. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 1028300001 | AOD navigation service initialization failed. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

let capabilities: aodNaviManager.AodNaviExtendDataType[] = aodNaviManager.getAodNaviExtendCapabilities();
hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in getting AOD navigation extend capabilities, capabilities: %{public}s', JSON.stringify(capabilities));
```

#### aodNaviManager.setupAodNaviConfig

setupAodNaviConfig(config: AodNaviConfig): Promise<void>

Initializes the AOD navigation configuration. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Device behavior differences:** This API is supported on phones with the AOD navigation feature. On phones that do not support AOD navigation, error code 801 is returned. You can call the [isAodNaviSupported](#aodnavimanagerisaodnavisupported) API to check whether the current device supports AOD navigation.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [AodNaviConfig](#aodnaviconfig) | Yes | AOD navigation configuration object. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported because the device is not supported by the chip. |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |
| 1028300003 | Service dependency error. |
| 1028300004 | The AOD navigation permission is not enabled. |
| 1028300005 | The AOD navigation switch is not enabled. |
| 1028300009 | Invalid AOD view data configuration. Possible causes: 1. Data count must be within the range of 1 to 6. 2. Data count does not match the number of configured entries. 3. Configuration includes items unsupported by the current device. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

let config: aodNaviManager.AodNaviConfig = {
  aliveStrategy: aodNaviManager.AodNaviAliveStrategy.KEEP_ALIVE,
  aodViewDataConfig: {
    aodViewDataCount: 4,
    aodViewDataTypes: [
      aodNaviManager.AodNaviBasicDataType.DISTANCE,
      aodNaviManager.AodNaviBasicDataType.STEPS,
      aodNaviManager.AodNaviBasicDataType.CURRENT_SPEED,
      aodNaviManager.AodNaviBasicDataType.OVERALL_ELAPSED_TIME
    ]
  },
  aodVoiceBroadcastConfig: {
    distance: 1000,
    timeInterval: 60,
    enableGpsBroadcast: true
  },
  aodProxyDataTypes: [
    aodNaviManager.AodNaviBasicDataType.DISTANCE,
    aodNaviManager.AodNaviBasicDataType.STEPS,
    aodNaviManager.AodNaviBasicDataType.CURRENT_SPEED
  ]
};

aodNaviManager.setupAodNaviConfig(config).then(() => {
  hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in setting up AOD navigation config.');
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'aodNavigationSample', 'Failed to set up AOD navigation config: %{public}d %{public}s', err.code, err.message);
});
```

#### aodNaviManager.onAodNaviEvent

onAodNaviEvent(callback: Callback<AodNaviEventInfo>): void

Registers a listener for AOD navigation events. Only one callback can be registered. Registering a new callback will overwrite the previous one.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[AodNaviEventInfo](#aodnavieventinfo)> | Yes | Callback for AOD navigation events. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |
| 1028300003 | Service dependency error. |
| 1028300004 | The AOD navigation permission is not enabled. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

aodNaviManager.onAodNaviEvent((eventInfo: aodNaviManager.AodNaviEventInfo) => {
  hilog.info(0x0000, 'aodNavigationSample', 'Received AOD navigation event: eventType: %{public}d, eventId: %{public}s', eventInfo.eventType, eventInfo.eventId);
  
  switch (eventInfo.eventType) {
    case aodNaviManager.AodNaviEventType.AOD_NAVI_ENTER:
      hilog.info(0x0000, 'aodNavigationSample', 'AOD navigation enter event handled.');
      break;
    case aodNaviManager.AodNaviEventType.AOD_NAVI_EXIT:
      hilog.info(0x0000, 'aodNavigationSample', 'AOD navigation exit event handled.');
      break;
    case aodNaviManager.AodNaviEventType.AOD_NAVI_DATA_CACHE:
      hilog.info(0x0000, 'aodNavigationSample', 'AOD navigation data cache event handled.');
      break;
    case aodNaviManager.AodNaviEventType.AOD_NAVI_VOICE_BROADCAST:
      hilog.info(0x0000, 'aodNavigationSample', 'AOD navigation voice broadcast event handled.');
      break;
  }
});
```

#### aodNaviManager.offAodNaviEvent

offAodNaviEvent(callback?: Callback<AodNaviEventInfo>): void

Unregisters the listener for AOD navigation events.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[AodNaviEventInfo](#aodnavieventinfo)> | No | Callback for AOD interaction events. If this parameter is not passed, all event listening will be stopped. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  aodNaviManager.offAodNaviEvent();
  hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in stopping AOD navigation event listener.');
  } catch (error) {
    hilog.error(0x0000, 'aodNavigationSample', 'Failed to stop AOD navigation event listener:  %{public}d %{public}s', error.code, error.message);
}
```

#### aodNaviManager.setPlanRouteToAod

setPlanRouteToAod(planRoutes: PlanRoute[], markPoints?: MarkPoint[]): Promise<void>

Sets the planned route and delivers the information to AOD Navigation Kit. The planned route is rendered on the AOD navigation screen. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Device behavior differences:** This API is supported on phones with the AOD navigation feature. On phones that do not support AOD navigation, error code 801 is returned. You can call the [isAodNaviSupported](#aodnavimanagerisaodnavisupported) API to check whether the current device supports AOD navigation.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| planRoutes | [PlanRoute](#planroute)[] | Yes | Planned route array. **Note**: The maximum size of the array is 50,000 route points. If the number of route points exceeds 50,000, the app needs to reduce the number of route points by thinning before delivering the information. |
| markPoints | [MarkPoint](#markpoint)[] | No | List of markers. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported because the device is not supported by the chip. |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |
| 1028300006 | The AOD navigation configuration has not been set up. |
| 1028300007 | The number of route points exceeds the limit. |
| 1028300011 | Failed to save the route points. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

let planRoutes: aodNaviManager.PlanRoute[] = [
  { longitude: 116.404, latitude: 39.915 },
  { longitude: 116.414, latitude: 39.925 },
  { longitude: 116.424, latitude: 39.935 }
];

let markPoints: aodNaviManager.MarkPoint[] = [
  { name: 'Start point', longitude: 116.404, latitude: 39.915 },
  { name: 'End point', longitude: 116.424, latitude: 39.935 }
];

aodNaviManager.setPlanRouteToAod(planRoutes, markPoints).then(() => {
  hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in setting plan route to AOD.');
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'aodNavigationSample', 'Failed to set plan route to AOD: %{public}d %{public}s', err.code, err.message);
});
```

#### aodNaviManager.setNaviDataToAod

setNaviDataToAod(eventId: string, aodNaviInteractData: AodNaviInteractData): Promise<void>

Synchronizes the track and navigation data generated by the app during the screen-on period to AOD Navigation Kit. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Device behavior differences:** This API is supported on phones with the AOD navigation feature. On phones that do not support AOD navigation, error code 801 is returned. You can call the [isAodNaviSupported](#aodnavimanagerisaodnavisupported) API to check whether the current device supports AOD navigation.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| eventId | string | Yes | ID of an AOD navigation event. |
| aodNaviInteractData | [AodNaviInteractData](#aodnaviinteractdata) | Yes | Track and navigation data generated by the app during the screen-on period. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported because the device is not supported by the chip. |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |
| 1028300006 | The AOD navigation configuration has not been set up. |
| 1028300007 | The number of route points exceeds the limit. |
| 1028300008 | Invalid event ID. |
| 1028300011 | Failed to save the route points. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

let eventId: string = 'event_123456';
let historyRoutes: aodNaviManager.HistoryRoute[] = [
  { timestamp: 1234567890, longitude: 116.404, latitude: 39.915 },
  { timestamp: 1234567891, longitude: 116.405, latitude: 39.916 }
];

let aodNaviData: aodNaviManager.AodNaviData = {
  timestamp: Date.now() / 1000,
  distance: 1000,
  steps: 1500,
  currentSpeed: 5.5
};

let aodNaviInteractData: aodNaviManager.AodNaviInteractData = {
  historyRoutes: historyRoutes,
  aodNaviData: aodNaviData
};

aodNaviManager.setNaviDataToAod(eventId, aodNaviInteractData).then(() => {
  hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in setting navigation data to AOD.');
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'aodNavigationSample', 'Failed to set navigation data to AOD: %{public}d %{public}s', err.code, err.message);
});
```

#### aodNaviManager.updateAodViewData

updateAodViewData(aodViewData: AodViewData): Promise<void>

Updates the AOD navigation view data. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Device behavior differences:** This API is supported on phones with the AOD navigation feature. On phones that do not support AOD navigation, error code 801 is returned. You can call the [isAodNaviSupported](#aodnavimanagerisaodnavisupported) API to check whether the current device supports AOD navigation.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| aodViewData | [AodViewData](#aodviewdata) | Yes | Configuration of AOD navigation view data. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported because the device is not supported by the chip. |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |
| 1028300006 | The AOD navigation configuration has not been set up. |
| 1028300010 | UpdateAodViewData must not be called under the hibernate strategy. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

let aodViewData: aodNaviManager.AodViewData = {
  "distance": 1500,
  "steps": 2000,
  "currentSpeed": 6.0
};

aodNaviManager.updateAodViewData(aodViewData).then(() => {
  hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in updating AOD view data.');
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'aodNavigationSample', 'Failed to update AOD view data: %{public}d %{public}s', err.code, err.message);
});
```

#### aodNaviManager.updateAppRecordStatus

updateAppRecordStatus(recordStatus: AppRecordStatus): Promise<void>

Updates the navigation record status of the app. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Device behavior differences:** This API is supported on phones with the AOD navigation feature. On phones that do not support AOD navigation, error code 801 is returned. You can call the [isAodNaviSupported](#aodnavimanagerisaodnavisupported) API to check whether the current device supports AOD navigation.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| recordStatus | [AppRecordStatus](#apprecordstatus) | Yes | Navigation record status of the app. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported because the device is not supported by the chip. |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |
| 1028300006 | The AOD navigation configuration has not been set up. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

aodNaviManager.updateAppRecordStatus(aodNaviManager.AppRecordStatus.RECORDING).then(() => {
  hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in updating app record status.');
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'aodNavigationSample', 'Failed to update app record status: %{public}d %{public}s', err.code, err.message);
});
```

#### aodNaviManager.onAltitudeClimbChange

onAltitudeClimbChange(callback: Callback<AltitudeClimbInfo>): void

Registers a listener for cumulative ascent data changes. Only one callback can be registered. Registering a new callback will overwrite the previous one.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Device behavior differences:** This API is supported on phones that support cumulative ascent data recording. On phones that do not support this feature, error code 801 is returned. You can call the [getAodNaviExtendCapabilities](#aodnavimanagergetaodnaviextendcapabilities) API to check whether the current device supports this feature.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[AltitudeClimbInfo](#altitudeclimbinfo)> | Yes | Callback used to return the cumulative ascent information. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 801 | The capability is not supported because the barometer is not supported. |
| 1028300001 | AOD navigation service initialization failed. |
| 1028300002 | Marshalling or unmarshalling error. |
| 1028300003 | Service dependency error. |
| 1028300006 | The AOD navigation configuration has not been set up. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
try {
  aodNaviManager.onAltitudeClimbChange((info: aodNaviManager.AltitudeClimbInfo) => {
    hilog.info(0x0000, 'aodNavigationSample', 'Altitude climb change - climbUp: %{public}d, climbDown: %{public}d', info.accumulateClimbUp, info.accumulateClimbDown);
  });
} catch (error) {
    hilog.error(0x0000, 'aodNavigationSample', 'Failed to subscribe altitude climb change: %{public}d %{public}s', error.code, error.message);
}
```

#### aodNaviManager.offAltitudeClimbChange

offAltitudeClimbChange(callback?: Callback<AltitudeClimbInfo>): void

Unregisters the listener for cumulative ascent data changes.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[AltitudeClimbInfo](#altitudeclimbinfo)> | No | Callback function. If this parameter is not passed, all callbacks are removed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-aodnavigation).

| ID | Error Message |
| --- | --- |
| 1028300002 | Marshalling or unmarshalling error. |

**Example:**

```
import { aodNaviManager } from '@kit.AODNavigationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

aodNaviManager.offAltitudeClimbChange();
hilog.info(0x0000, 'aodNavigationSample', 'Succeeded in unsubscribing from altitude climb change.');
```

#### AodNaviConfig

Defines configuration items for AOD navigation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| aliveStrategy | [AodNaviAliveStrategy](#aodnavialivestrategy) | No | No | App running strategy adopted during AOD navigation. **Note**: For details about the operational differences caused by different configurations, please refer to [Mechanism](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/aodnavigation-introduction#mechanism). |
| aodViewDataConfig | [AodViewDataConfig](#aodviewdataconfig) | No | No | Configuration of AOD navigation view data items. |
| aodVoiceBroadcastConfig | [AodVoiceBroadcastConfig](#aodvoicebroadcastconfig) | No | Yes | Configuration of AOD navigation voice broadcast. **Note**: It needs to be configured only when the app running strategy is hibernation. |
| aodProxyDataTypes | [AodNaviDataType](#aodnavidatatype)[] | No | Yes | Configuration of AOD navigation proxy data items. **Note**: During AOD navigation, these data items are computed by AOD Navigation Kit as a proxy. This object needs to be configured only when the app running strategy is hibernation. |

#### AodNaviInteractData

Defines the data exchanged between the app and AOD Navigation Kit.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| historyRoutes | [HistoryRoute](#historyroute)[] | No | No | List of historical track points. **Note**: It contains the track data generated by the app during the screen-on period and by the AOD module as a proxy during the AOD navigation period. The maximum size of the array is 50,000 track points. |
| aodNaviData | [AodNaviData](#aodnavidata) | No | No | Navigation data. **Note**: It contains the navigation data (such as distance and step count) generated by the app during the screen-on period and by the AOD module as a proxy during the AOD navigation period. |
| historyClimbInfo | [AltitudeClimbInfo](#altitudeclimbinfo)[] | No | Yes | Historical ascent information. **Note**: It contains the ascent data generated by the app during the screen-on period and by the AOD module as a proxy during the AOD navigation period. |

#### AltitudeClimbInfo

Defines the ascent information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| timestamp | number | No | Yes | Timestamp representing the generation time of the cumulative ascent data, in seconds. The value must be an integer. |
| accumulateClimbUp | number | No | No | Cumulative ascent, in meters. The value must be an integer. |
| accumulateClimbDown | number | No | No | Cumulative descent, in meters. The value must be an integer. |

#### AodNaviData

Defines the AOD navigation data, including distance, step count, and step cadence.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| timestamp | number | No | No | Timestamp representing the generation time of the navigation data, in seconds. The value must be an integer. |
| lastBroadcastTimestamp | number | No | Yes | Timestamp representing the last broadcast time, in seconds. The value must be an integer. |
| distance | number | No | Yes | Distance, in kilometers. The value contains two decimal places. |
| steps | number | No | Yes | Step count. |
| cadence | number | No | Yes | Step cadence, in steps per minute. The value must be an integer. |
| overallElapsedTime | number | No | Yes | Total duration, in seconds. |
| sportElapsedTime | number | No | Yes | Workout duration, in seconds. |
| currentSpeed | number | No | Yes | Current speed, in kilometers per hour. |
| overallAvgSpeed | number | No | Yes | Overall average speed, in kilometers per hour. |
| sportAvgSpeed | number | No | Yes | Average speed during workout, in kilometers per hour. |
| currentPace | number | No | Yes | Current pace, in minutes per kilometer. |
| avgPace | number | No | Yes | Average pace, in minutes per kilometer. |
| altitudeClimbInfo | [AltitudeClimbInfo](#altitudeclimbinfo) | No | Yes | Cumulative ascent information. |

#### AodVoiceBroadcastConfig

Defines the configuration items for AOD navigation voice broadcast.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| distance | number | No | Yes | Distance to a milestone, in kilometers. The value must be an integer. |
| timeInterval | number | No | Yes | Time interval threshold, in minutes. |
| yawDistanceThreshold | number | No | Yes | Off-route distance threshold, in kilometers. |
| yawIntervalSeconds | number | No | Yes | Interval for broadcasting off-route events, in seconds. The value must be an integer. |
| enableGpsBroadcast | boolean | No | Yes | Indicates whether to enable GPS status change broadcast. |
| altitudeClimbUpThreshold | number | No | Yes | Cumulative ascent threshold, in meters. The value must be an integer. |
| altitudeClimbDownThreshold | number | No | Yes | Cumulative descent threshold, in meters. The value must be an integer. |
| speedThreshold | number | No | Yes | Speed threshold, in kilometers per hour. |
| markPointDistanceThreshold | number[] | No | Yes | Threshold of the distance to a marker, in meters. |
| broadcastContent | [AodNaviDataType](#aodnavidatatype)[] | No | Yes | AOD navigation broadcast content. |

#### AodViewDataConfig

Defines the configuration items for AOD navigation view data.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| aodViewDataCount | number | No | No | Number of data items. The value must be an integer within the range of [1,6]. |
| aodViewDataTypes | [AodNaviDataType](#aodnavidatatype)[] | No | No | List of AOD navigation view data. The AOD screen layout follows the order defined by the app. **Note**: If the app running strategy is keep-alive, capability checks can be skipped and all configurations can be applied directly. Otherwise, extended capability support must be checked before configuration. |

#### PlanRoute

Defines the planned route information, including the longitude and latitude. The GCJ-02 coordinate system is used.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| longitude | number | No | No | Longitude. |
| latitude | number | No | No | Latitude. |

#### HistoryRoute

Defines the historical track information. The GCJ-02 coordinate system is used.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| timestamp | number | No | No | Timestamp, in milliseconds. |
| longitude | number | No | No | Longitude. |
| latitude | number | No | No | Latitude. |
| altitude | number | No | Yes | Altitude, in meters. The value must be an integer. |
| hSpeed | number | No | Yes | Horizontal speed, in kilometers per hour. |

#### MarkPoint

Defines marker information. The GCJ-02 coordinate system is used.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | Yes | Marker name. |
| longitude | number | No | No | Longitude. |
| latitude | number | No | No | Latitude. |

#### AodNaviEventInfo

Defines information about an AOD navigation event.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| eventId | string | Yes | No | Unique event ID. |
| eventType | [AodNaviEventType](#aodnavieventtype) | No | No | Event type. |
| eventData | [AodNaviInteractData](#aodnaviinteractdata) \| [VoiceBroadcastData](#voicebroadcastdata) | No | Yes | Data exchanged between the app and AOD Navigation Kit or the voice broadcast data. |

#### VoiceBroadcastData

Defines the voice broadcast data.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| timestamp | number | No | No | Timestamp representing the voice broadcast triggering time, in seconds. The value must be an integer. |
| voiceBroadcastEvent | [VoiceBroadcastEvent](#voicebroadcastevent) | No | No | Type of the voice broadcast event. |
| voiceBroadcastParam | number \| [GPSStatus](#gpsstatus) \| [MarkPointIndexToDistance](#markpointindextodistance) | No | No | Voice broadcast parameters. |
| voiceBroadcastContent | [AodNaviData](#aodnavidata) | No | No | Voice broadcast content. |

#### AodNaviDataType

type AodNaviDataType = AodNaviBasicDataType | AodNaviExtendDataType

Represents AOD navigation service data types, including basic data types and extended data types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Type | Description |
| --- | --- |
| [AodNaviBasicDataType](#aodnavibasicdatatype) | Basic AOD navigation data types. |
| [AodNaviExtendDataType](#aodnaviextenddatatype) | Extended AOD navigation data types. |

#### AodViewData

type AodViewData = Partial<Record<AodNaviDataType, number>>

Defines the AOD navigation view data, which is used to update the data items displayed during AOD navigation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Type | Description |
| --- | --- |
| Record<[AodNaviDataType](#aodnavidatatype), number> | Mapping from AOD navigation data types to numeric values. |

#### MarkPointIndexToDistance

type MarkPointIndexToDistance = Record<number, number>

Defines the mapping from a marker index to distance, which is used for AOD navigation voice broadcast.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Type | Description |
| --- | --- |
| Record<number, number> | Mapping from a marker index to distance, which is used for voice broadcast. |

#### AodNaviBasicDataType

Enumerates the basic AOD navigation data types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| DISTANCE | 'distance' | Distance. |
| STEPS | 'steps' | Step count. |
| CADENCE | 'cadence' | Step cadence. |
| OVERALL_ELAPSED_TIME | 'overallElapsedTime' | Total elapsed time. |
| SPORT_ELAPSED_TIME | 'sportElapsedTime' | Workout duration. |
| CURRENT_SPEED | 'currentSpeed' | Current speed. |
| OVERALL_AVG_SPEED | 'overallAvgSpeed' | Overall average speed. |
| SPORT_AVG_SPEED | 'sportAvgSpeed' | Average speed during workout. |
| CURRENT_PACE | 'currentPace' | Current pace. |
| AVG_PACE | 'avgPace' | Average pace. |

#### AodNaviExtendDataType

Enumerates the extended AOD navigation data types. The availability of extended data types depends on the device hardware capabilities.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| ALTITUDE_CLIMB_UP | 'altitudeClimbUp' | Cumulative ascent. |
| ALTITUDE_CLIMB_DOWN | 'altitudeClimbDown' | Cumulative descent. |

#### AodNaviEventType

Enumerates the callback types of AOD navigation events.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| AOD_NAVI_ENTER | 0 | AOD navigation starts when the device enters AOD mode. **Note**: After receiving this callback event, the app needs to complete the following operations: 1. Call the [setNaviDataToAod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/aodnavigation-aodnavimanager#aodnavimanagersetnavidatatoaod) API to deliver the track and navigation data generated by the app during the screen-on period to AOD Navigation Kit. 2. If the app enters hibernation in AOD mode, you are advised to release continuous tasks 5 seconds later to balance the performance, and proactively discard the data returned during this period. 3. If the app remains alive in AOD mode, your app can start a scheduled update task and update the AOD data through the [updateAodViewData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/aodnavigation-aodnavimanager#aodnavimanagerupdateaodviewdata) API. The maximum update frequency is once per second. |
| AOD_NAVI_EXIT | 1 | When the device screen turns on, AOD navigation ends. **Note**: After receiving this callback event, the app needs to complete the following operations: 1. If the app enters hibernation in AOD mode, the callback returns the track points and navigation data generated by the AOD module as a proxy during AOD navigation. After receiving the data, the app merges the data. 2. If the app remains alive in AOD mode, it needs to suspend updating the data items on the AOD screen. |
| AOD_NAVI_DATA_CACHE | 2 | AOD navigation data cache event. **Note**: When the data cache of AOD Navigation Kit reaches its limit (1440 track points), the navigation data cached during AOD navigation is returned to the app. |
| AOD_NAVI_VOICE_BROADCAST | 3 | Voice broadcast event during AOD navigation. **Note**: If the voice broadcast conditions are met during AOD navigation, the app needs to perform voice broadcast after receiving the broadcast event, since AOD Navigation Kit does not support the voice broadcast capability. |

#### VoiceBroadcastEvent

Enumerates the types of voice broadcast events.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| DISTANCE | 0 | Distance. |
| TIME | 1 | Time. |
| YAW | 2 | Off-route distance. |
| GPS_STATUS_CHANGE | 3 | GPS status change. |
| ALTITUDE_CLIMB_UP | 4 | Cumulative ascent. |
| ALTITUDE_CLIMB_DOWN | 5 | Cumulative descent. |
| SPEED | 6 | Speed threshold. |
| MARK_POINT | 7 | Distance to a marker. |

#### AodNaviAliveStrategy

Enumerates app running strategies during AOD navigation, including app hibernation and keep-alive.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| HIBERNATE | 1 | App hibernation. **Note**: During AOD navigation, the navigation service is provided by the AOD module as a proxy, and the data displayed on the AOD navigation screen is generated by the AOD module. |
| KEEP_ALIVE | 2 | App keep-alive. **Note**: During AOD navigation, the navigation service is still running in the app, and the data displayed on the AOD navigation screen comes from the app. |

#### GPSStatus

Enumerates the GPS statuses.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| LOCATING | 0 | Locating. |
| CONNECTED | 1 | Connected. |
| DISCONNECTED | 2 | Disconnected. |

#### AppRecordStatus

Enumerates navigation record statuses of the app.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PhoneService.AodNaviService

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| RECORDING | 0 | Recording. |
| PAUSED | 1 | Paused. **Note**: When the in-app navigation is paused, AOD Navigation Kit suspends the computation performed by the service proxy, and no content is displayed on the AOD screen. |
