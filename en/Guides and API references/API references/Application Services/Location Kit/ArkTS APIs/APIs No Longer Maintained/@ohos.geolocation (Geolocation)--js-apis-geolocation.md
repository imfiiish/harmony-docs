---
title: "@ohos.geolocation (Geolocation)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocation
fileName: js-apis-geolocation
lang: en
section: "Guides and API references > API references > Application Services > Location Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 11:55:10"
---
# @ohos.geolocation (Geolocation)

The **geolocation** module provides a wide array of location services, including GNSS positioning, network positioning, geocoding, reverse geocoding, and geofencing.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs provided by this module are no longer maintained since API version 9. You are advised to use [geoLocationManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager).

This module supports only the WGS-84 coordinate system.

#### Applying for Permissions

Before using basic location capabilities, check whether your application has been granted the permission to access the device location information. If not, your application needs to obtain the permission from the user as described below.

The system provides the following location permissions:

- ohos.permission.LOCATION
- ohos.permission.APPROXIMATELY_LOCATION
- ohos.permission.LOCATION_IN_BACKGROUND

If your application needs to access the device location information, it must first apply for required permissions. Specifically speaking:

API versions earlier than 9: Apply for **ohos.permission.LOCATION**.

API version 9 and later: Apply for **ohos.permission.APPROXIMATELY_LOCATION**, or apply for **ohos.permission.APPROXIMATELY_LOCATION** and **ohos.permission.LOCATION**. Note that **ohos.permission.LOCATION** cannot be applied for separately.

| API Version | Location Permission | Permission Application Result | Location Accuracy |
| --- | --- | --- | --- |
| Earlier than 9 | ohos.permission.LOCATION | Successful | Location accurate to meters. |
| 9 and later | ohos.permission.LOCATION | Failed | No location obtained. |
| 9 and later | ohos.permission.APPROXIMATELY_LOCATION | Successful | Location accurate to 5 kilometers. |
| 9 and later | ohos.permission.APPROXIMATELY_LOCATION and ohos.permission.LOCATION | Successful | Location accurate to meters. |

To access the device location information when running in the background, an application needs to request for a continuous task of the LOCATION type. In this way, the system continues to report device location information after your application moves to the background. For details about how to request for a continuous task, see [Continuous Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task).

A user can grant the **ohos.permission.LOCATION_IN_BACKGROUND** permission for an application on the setting page. For details, see [ohos.permission.LOCATION_IN_BACKGROUND](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionlocation_in_background).

You can declare the required permission in your application's configuration file. For details, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).

#### Modules to Import

```
import geolocation from '@ohos.geolocation';
```

#### geolocation.on('locationChange')(deprecated)

on(type: 'locationChange', request: LocationRequest, callback: Callback<Location>): void

Registers a listener for location changes with a location request initiated. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.on('locationChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageronlocationchange) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **locationChange** indicates a location change event. |
| request | [LocationRequest](#locationrequestdeprecated) | Yes | Location request. |
| callback | Callback<[Location](#locationdeprecated)> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let requestInfo:geolocation.LocationRequest = {'priority': 0x203, 'scenario': 0x300, 'timeInterval': 0, 'distanceInterval': 0, 'maxAccuracy': 0};
let locationChange = (location:geolocation.Location):void => {
    console.info('locationChanger: data: ' + JSON.stringify(location));
};
geolocation.on('locationChange', requestInfo, locationChange);
```

#### geolocation.off('locationChange')(deprecated)

off(type: 'locationChange', callback?: Callback<Location>): void

Unregisters the listener for location changes with the corresponding location request deleted.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.off('locationChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerofflocationchange) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **locationChange** indicates a location change event. |
| callback | Callback<[Location](#locationdeprecated)> | No | Callback to unregister. The callback must be the same as that passed by the **on** API. If this parameter is not specified, all callbacks of the specified event type are unregistered. |

**Example**

```
import geolocation from '@ohos.geolocation';
let requestInfo:geolocation.LocationRequest = {'priority': 0x203, 'scenario': 0x300, 'timeInterval': 0, 'distanceInterval': 0, 'maxAccuracy': 0};
let locationChange = (location:geolocation.Location):void => {
    console.info('locationChanger: data: ' + JSON.stringify(location));
};
geolocation.on('locationChange', requestInfo, locationChange);
geolocation.off('locationChange', locationChange);
```

#### geolocation.on('locationServiceState')(deprecated)

on(type: 'locationServiceState', callback: Callback<boolean>): void

Registers a listener for location service status change events. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.on('locationEnabledChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageronlocationenabledchange) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **locationServiceState** indicates a location service status change event. |
| callback | Callback<boolean> | Yes | Callback used to return the result. The value **true** indicates that the location service is enabled, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
let locationServiceState = (state:boolean):void => {
    console.info('locationServiceState: ' + JSON.stringify(state));
}
geolocation.on('locationServiceState', locationServiceState);
```

#### geolocation.off('locationServiceState')(deprecated)

off(type: 'locationServiceState', callback?: Callback<boolean>): void

Unregisters the listener for location service status change events.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.off('locationEnabledChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerofflocationenabledchange) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **locationServiceState** indicates a location service status change event. |
| callback | Callback<boolean> | No | Callback to unregister. The value **true** indicates that the location service is enabled, and the value **false** indicates the opposite. The callback must be the same as that passed by the **on** API. If this parameter is not specified, all callbacks of the specified event type are unregistered. |

**Example**

```
import geolocation from '@ohos.geolocation';
let locationServiceState = (state:boolean):void => {
    console.info('locationServiceState: state: ' + JSON.stringify(state));
}
geolocation.on('locationServiceState', locationServiceState);
geolocation.off('locationServiceState', locationServiceState);
```

#### geolocation.on('cachedGnssLocationsReporting')(deprecated)

on(type: 'cachedGnssLocationsReporting', request: CachedGnssLocationsRequest, callback: Callback<Array<Location>>): void

Registers a listener for cached GNSS location reports. This API uses an asynchronous callback to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.on('cachedGnssLocationsChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageroncachedgnsslocationschange).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **cachedGnssLocationsReporting** indicates reporting of cached GNSS locations. |
| request | [CachedGnssLocationsRequest](#cachedgnsslocationsrequestdeprecated) | Yes | Request for reporting cached GNSS location. |
| callback | Callback<Array<[Location](#locationdeprecated)>> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let cachedLocationsCb = (locations:Array<geolocation.Location>):void => {
    console.info('cachedGnssLocationsReporting: locations: ' + JSON.stringify(locations));
}
let requestInfo:geolocation.CachedGnssLocationsRequest = {'reportingPeriodSec': 10, 'wakeUpCacheQueueFull': true};
geolocation.on('cachedGnssLocationsReporting', requestInfo, cachedLocationsCb);
```

#### geolocation.off('cachedGnssLocationsReporting')(deprecated)

off(type: 'cachedGnssLocationsReporting', callback?: Callback<Array<Location>>): void

Unregisters the listener for cached GNSS location reports.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.off('cachedGnssLocationsChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageroffcachedgnsslocationschange).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **cachedGnssLocationsReporting** indicates reporting of cached GNSS locations. |
| callback | Callback<Array<[Location](#locationdeprecated)>> | No | Callback to unregister. The callback must be the same as that passed by the **on** API. If this parameter is not specified, all callbacks of the specified event type are unregistered. |

**Example**

```
import geolocation from '@ohos.geolocation';
let cachedLocationsCb = (locations:Array<geolocation.Location>):void => {
    console.info('cachedGnssLocationsReporting: locations: ' + JSON.stringify(locations));
}
let requestInfo:geolocation.CachedGnssLocationsRequest = {'reportingPeriodSec': 10, 'wakeUpCacheQueueFull': true};
geolocation.on('cachedGnssLocationsReporting', requestInfo, cachedLocationsCb);
geolocation.off('cachedGnssLocationsReporting');
```

#### geolocation.on('gnssStatusChange')(deprecated)

on(type: 'gnssStatusChange', callback: Callback<SatelliteStatusInfo>): void

Registers a listener for GNSS satellite status change events. This API uses an asynchronous callback to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.on('satelliteStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageronsatellitestatuschange).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **gnssStatusChange** indicates a GNSS satellite status change. |
| callback | Callback<[SatelliteStatusInfo](#satellitestatusinfodeprecated)> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let gnssStatusCb = (satelliteStatusInfo:geolocation.SatelliteStatusInfo):void => {
    console.info('gnssStatusChange: ' + JSON.stringify(satelliteStatusInfo));
}
geolocation.on('gnssStatusChange', gnssStatusCb);
```

#### geolocation.off('gnssStatusChange')(deprecated)

off(type: 'gnssStatusChange', callback?: Callback<SatelliteStatusInfo>): void

Unregisters the listener for GNSS satellite status change events.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.off('satelliteStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageroffsatellitestatuschange).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **gnssStatusChange** indicates a GNSS satellite status change. |
| callback | Callback<[SatelliteStatusInfo](#satellitestatusinfodeprecated)> | No | Callback to unregister. The callback must be the same as that passed by the **on** API. If this parameter is not specified, all callbacks of the specified event type are unregistered. |

**Example**

```
import geolocation from '@ohos.geolocation';
let gnssStatusCb = (satelliteStatusInfo:geolocation.SatelliteStatusInfo) => {
    console.info('gnssStatusChange: ' + JSON.stringify(satelliteStatusInfo));
}
geolocation.on('gnssStatusChange', gnssStatusCb);
geolocation.off('gnssStatusChange', gnssStatusCb);
```

#### geolocation.on('nmeaMessageChange')(deprecated)

on(type: 'nmeaMessageChange', callback: Callback<string>): void

Registers a listener for GNSS NMEA message change events. This API uses an asynchronous callback to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.on('nmeaMessage')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageronnmeamessage).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **nmeaMessageChange** indicates a GNSS NMEA message change. |
| callback | Callback<string> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let nmeaCb = (str:string):void => {
    console.info('nmeaMessageChange: ' + JSON.stringify(str));
}
geolocation.on('nmeaMessageChange', nmeaCb );
```

#### geolocation.off('nmeaMessageChange')(deprecated)

off(type: 'nmeaMessageChange', callback?: Callback<string>): void

Unregisters the listener for GNSS NMEA message change events.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.off('nmeaMessage')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageroffnmeamessage).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **nmeaMessageChange** indicates a GNSS NMEA message change. |
| callback | Callback<string> | No | Callback to unregister. The callback must be the same as that passed by the **on** API. If this parameter is not specified, all callbacks of the specified event type are unregistered. |

**Example**

```
import geolocation from '@ohos.geolocation';
let nmeaCb = (str:string):void => {
    console.info('nmeaMessageChange: ' + JSON.stringify(str));
}
geolocation.on('nmeaMessageChange', nmeaCb);
geolocation.off('nmeaMessageChange', nmeaCb);
```

#### geolocation.on('fenceStatusChange')(deprecated)

on(type: 'fenceStatusChange', request: GeofenceRequest, want: WantAgent): void

Registers a listener for status change events of the specified geofence. This API uses an asynchronous callback to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.on('gnssFenceStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerongnssfencestatuschange).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geofence

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **fenceStatusChange** indicates a geofence status change. |
| request | [GeofenceRequest](#geofencerequestdeprecated) | Yes | Geofencing request. |
| want | [WantAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent) | Yes | **WantAgent** used to receive geofence (entrance or exit) events. |

**Example**

```
import geolocation from '@ohos.geolocation';
import wantAgent from '@ohos.app.ability.wantAgent';

let wantAgentInfo:wantAgent.WantAgentInfo = {
    wants: [
        {
            bundleName: "com.example.myapplication",
            abilityName: "EntryAbility",
            action: "action1"
        }
    ],
    operationType: wantAgent.OperationType.START_ABILITY,
    requestCode: 0,
    wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG],
};

wantAgent.getWantAgent(wantAgentInfo).then((wantAgentObj) => {
  let requestInfo:geolocation.GeofenceRequest = {'priority': 0x201, 'scenario': 0x301, "geofence": {"latitude": 31.12, "longitude": 121.11, "radius": 100, "expiration": 10000}};
  geolocation.on('fenceStatusChange', requestInfo, wantAgentObj);
});
```

#### geolocation.off('fenceStatusChange')(deprecated)

off(type: 'fenceStatusChange', request: GeofenceRequest, want: WantAgent): void

Unregisters the listener for status change events of the specified geofence.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.off('gnssFenceStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageroffgnssfencestatuschange).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geofence

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **fenceStatusChange** indicates a geofence status change. |
| request | [GeofenceRequest](#geofencerequestdeprecated) | Yes | Geofencing request. |
| want | [WantAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent) | Yes | **WantAgent** used to receive geofence (entrance or exit) events. |

**Example**

```
import geolocation from '@ohos.geolocation';
import wantAgent from '@ohos.app.ability.wantAgent';

let wantAgentInfo:wantAgent.WantAgentInfo = {
    wants: [
        {
            bundleName: "com.example.myapplication",
            abilityName: "EntryAbility",
            action: "action1",
        }
    ],
    operationType: wantAgent.OperationType.START_ABILITY,
    requestCode: 0,
    wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
};

wantAgent.getWantAgent(wantAgentInfo).then((wantAgentObj) => {
  let requestInfo:geolocation.GeofenceRequest = {'priority': 0x201, 'scenario': 0x301, "geofence": {"latitude": 31.12, "longitude": 121.11, "radius": 100, "expiration": 10000}};
  geolocation.on('fenceStatusChange', requestInfo, wantAgentObj);
  geolocation.off('fenceStatusChange', requestInfo, wantAgentObj);
});
```

#### geolocation.getCurrentLocation(deprecated)

getCurrentLocation(request: CurrentLocationRequest, callback: AsyncCallback<Location>): void

Obtains the current position. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getCurrentLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| request | [CurrentLocationRequest](#currentlocationrequestdeprecated) | Yes | Location request. |
| callback | AsyncCallback<[Location](#locationdeprecated)> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
import BusinessError from "@ohos.base"
let requestInfo:geolocation.CurrentLocationRequest = {'priority': 0x203, 'scenario': 0x300,'maxAccuracy': 0};
let locationChange = (err:BusinessError.BusinessError, location:geolocation.Location) => {
    if (err) {
        console.info('locationChanger: err=' + JSON.stringify(err));
    }
    if (location) {
        console.info('locationChanger: location=' + JSON.stringify(location));
    }
};
geolocation.getCurrentLocation(requestInfo, locationChange);
```

#### geolocation.getCurrentLocation(deprecated)

getCurrentLocation(callback: AsyncCallback<Location>): void

Obtains the current position. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getCurrentLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[Location](#locationdeprecated)> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
import BusinessError from "@ohos.base"
let locationChange = (err:BusinessError.BusinessError, location:geolocation.Location):void => {
    if (err) {
        console.info('locationChanger: err=' + JSON.stringify(err));
    }
    if (location) {
        console.info('locationChanger: location=' + JSON.stringify(location));
    }
};
geolocation.getCurrentLocation(locationChange);
```

#### geolocation.getCurrentLocation(deprecated)

getCurrentLocation(request?: CurrentLocationRequest): Promise<Location>

Obtains the current position. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getCurrentLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation-2) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| request | [CurrentLocationRequest](#currentlocationrequestdeprecated) | No | Location request. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Location](#locationdeprecated)> | Promise used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let requestInfo:geolocation.CurrentLocationRequest = {'priority': 0x203, 'scenario': 0x300,'maxAccuracy': 0};
geolocation.getCurrentLocation(requestInfo).then((result) => {
    console.info('current location: ' + JSON.stringify(result));
});
```

#### geolocation.getLastLocation(deprecated)

getLastLocation(callback: AsyncCallback<Location>): void

Obtains the previous location. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getLastLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetlastlocation) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[Location](#locationdeprecated)> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.getLastLocation((err, data) => {
    if (err) {
        console.info('getLastLocation: err=' + JSON.stringify(err));
    }
    if (data) {
        console.info('getLastLocation: data=' + JSON.stringify(data));
    }
});
```

#### geolocation.getLastLocation(deprecated)

getLastLocation(): Promise<Location>

Obtains the previous location. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getLastLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetlastlocation) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Location](#locationdeprecated)> | Promise used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.getLastLocation().then((result) => {
    console.info('getLastLocation: result: ' + JSON.stringify(result));
});
```

#### geolocation.isLocationEnabled(deprecated)

isLocationEnabled(callback: AsyncCallback<boolean>): void

Checks whether the location service is enabled. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.isLocationEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerislocationenabled) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. The value **true** indicates that the location service is enabled, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.isLocationEnabled((err, data) => {
    if (err) {
        console.info('isLocationEnabled: err=' + JSON.stringify(err));
    }
    if (data) {
        console.info('isLocationEnabled: data=' + JSON.stringify(data));
    }
});
```

#### geolocation.isLocationEnabled(deprecated)

isLocationEnabled(): Promise<boolean>

Checks whether the location service is enabled. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.isLocationEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerislocationenabled) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the location service is enabled, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.isLocationEnabled().then((result) => {
    console.info('promise, isLocationEnabled: ' + JSON.stringify(result));
});
```

#### geolocation.requestEnableLocation(deprecated)

requestEnableLocation(callback: AsyncCallback<boolean>): void

Sends a request for enabling the location service. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. It is recommended that the application display a dialog box to request the user to go to **Settings** to enable the location function and specify the scenarios in which the location information will be used in the dialog box.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. The value **true** indicates that the location service is enabled, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.requestEnableLocation((err, data) => {
    if (err) {
        console.info('requestEnableLocation: err=' + JSON.stringify(err));
    }
    if (data) {
        console.info('requestEnableLocation: data=' + JSON.stringify(data));
    }
});
```

#### geolocation.requestEnableLocation(deprecated)

requestEnableLocation(): Promise<boolean>

Sends a request for enabling the location service. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9. It is recommended that the application display a dialog box to request the user to go to **Settings** to enable the location function and specify the scenarios in which the location information will be used in the dialog box.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the location service is enabled, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.requestEnableLocation().then((result) => {
    console.info('promise, requestEnableLocation: ' + JSON.stringify(result));
});
```

#### geolocation.isGeoServiceAvailable(deprecated)

isGeoServiceAvailable(callback: AsyncCallback<boolean>): void

Checks whether the (reverse) geocoding service is available. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.isGeocoderAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerisgeocoderavailable) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. The value **true** indicates that the (reverse) geocoding service is available, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.isGeoServiceAvailable((err, data) => {
    if (err) {
        console.info('isGeoServiceAvailable: err=' + JSON.stringify(err));
    }
    if (data) {
        console.info('isGeoServiceAvailable: data=' + JSON.stringify(data));
    }
});
```

#### geolocation.isGeoServiceAvailable(deprecated)

isGeoServiceAvailable(): Promise<boolean>

Checks whether the (reverse) geocoding service is available. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.isGeocoderAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerisgeocoderavailable) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the (reverse) geocoding service is available, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.isGeoServiceAvailable().then((result) => {
    console.info('promise, isGeoServiceAvailable: ' + JSON.stringify(result));
});
```

#### geolocation.getAddressesFromLocation(deprecated)

getAddressesFromLocation(request: ReverseGeoCodeRequest, callback: AsyncCallback<Array<GeoAddress>>): void

Converts coordinates into geographic descriptions through reverse geocoding. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getAddressesFromLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocation) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| request | [ReverseGeoCodeRequest](#reversegeocoderequestdeprecated) | Yes | Reverse geocoding request. |
| callback | AsyncCallback<Array<[GeoAddress](#geoaddressdeprecated)>> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let reverseGeocodeRequest:geolocation.ReverseGeoCodeRequest = {"latitude": 31.12, "longitude": 121.11, "maxItems": 1};
geolocation.getAddressesFromLocation(reverseGeocodeRequest, (err, data) => {
    if (err) {
        console.info('getAddressesFromLocation: err=' + JSON.stringify(err));
    }
    if (data) {
        console.info('getAddressesFromLocation: data=' + JSON.stringify(data));
    }
});
```

#### geolocation.getAddressesFromLocation(deprecated)

getAddressesFromLocation(request: ReverseGeoCodeRequest): Promise<Array<GeoAddress>>

Converts coordinates into geographic descriptions through reverse geocoding. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getAddressesFromLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocation-1) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| request | [ReverseGeoCodeRequest](#reversegeocoderequestdeprecated) | Yes | Reverse geocoding request. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[GeoAddress](#geoaddressdeprecated)>> | Promise used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let reverseGeocodeRequest:geolocation.ReverseGeoCodeRequest = {"latitude": 31.12, "longitude": 121.11, "maxItems": 1};
geolocation.getAddressesFromLocation(reverseGeocodeRequest).then((data) => {
    console.info('getAddressesFromLocation: ' + JSON.stringify(data));
});
```

#### geolocation.getAddressesFromLocationName(deprecated)

getAddressesFromLocationName(request: GeoCodeRequest, callback: AsyncCallback<Array<GeoAddress>>): void

Converts geographic descriptions into coordinates through geocoding. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getAddressesFromLocationName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocationname) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| request | [GeoCodeRequest](#geocoderequestdeprecated) | Yes | Geocoding request. |
| callback | AsyncCallback<Array<[GeoAddress](#geoaddressdeprecated)>> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let geocodeRequest:geolocation.GeoCodeRequest = {"description": "No. xx, xx Road, Pudong District, Shanghai", "maxItems": 1};
geolocation.getAddressesFromLocationName(geocodeRequest, (err, data) => {
    if (err) {
        console.info('getAddressesFromLocationName: err=' + JSON.stringify(err));
    }
    if (data) {
        console.info('getAddressesFromLocationName: data=' + JSON.stringify(data));
    }
});
```

#### geolocation.getAddressesFromLocationName(deprecated)

getAddressesFromLocationName(request: GeoCodeRequest): Promise<Array<GeoAddress>>

Converts geographic descriptions into coordinates through geocoding. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [geoLocationManager.getAddressesFromLocationName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocationname-1) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| request | [GeoCodeRequest](#geocoderequestdeprecated) | Yes | Geocoding request. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[GeoAddress](#geoaddressdeprecated)>> | Promise used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
let geocodeRequest:geolocation.GeoCodeRequest = {"description": "No. xx, xx Road, Pudong District, Shanghai", "maxItems": 1};
geolocation.getAddressesFromLocationName(geocodeRequest).then((result) => {
    console.info('getAddressesFromLocationName: ' + JSON.stringify(result));
});
```

#### geolocation.getCachedGnssLocationsSize(deprecated)

getCachedGnssLocationsSize(callback: AsyncCallback<number>): void

Obtains the number of cached GNSS locations. This API uses an asynchronous callback to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.getCachedGnssLocationsSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcachedgnsslocationssize).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<number> | Yes | Callback used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.getCachedGnssLocationsSize((err, size) => {
    if (err) {
        console.info('getCachedGnssLocationsSize: err=' + JSON.stringify(err));
    }
    if (size) {
        console.info('getCachedGnssLocationsSize: size=' + JSON.stringify(size));
    }
});
```

#### geolocation.getCachedGnssLocationsSize(deprecated)

getCachedGnssLocationsSize(): Promise<number>;

Obtains the number of cached GNSS locations. This API uses a promise to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.getCachedGnssLocationsSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcachedgnsslocationssize-1).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the result. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.getCachedGnssLocationsSize().then((result) => {
    console.info('promise, getCachedGnssLocationsSize: ' + JSON.stringify(result));
});
```

#### geolocation.flushCachedGnssLocations(deprecated)

flushCachedGnssLocations(callback: AsyncCallback<boolean>): void

Obtains all cached GNSS locations and clears the GNSS cache queue. This API uses an asynchronous callback to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.flushCachedGnssLocations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerflushcachedgnsslocations).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. The value **true** indicates that the operation is successful, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.flushCachedGnssLocations((err, result) => {
    if (err) {
        console.info('flushCachedGnssLocations: err=' + JSON.stringify(err));
    }
    if (result) {
        console.info('flushCachedGnssLocations: result=' + JSON.stringify(result));
    }
});
```

#### geolocation.flushCachedGnssLocations(deprecated)

flushCachedGnssLocations(): Promise<boolean>

Obtains all cached GNSS locations and clears the GNSS cache queue. This API uses a promise to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.flushCachedGnssLocations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerflushcachedgnsslocations-1).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the operation is successful, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
geolocation.flushCachedGnssLocations().then((result) => {
    console.info('promise, flushCachedGnssLocations: ' + JSON.stringify(result));
});
```

#### geolocation.sendCommand(deprecated)

sendCommand(command: LocationCommand, callback: AsyncCallback<boolean>): void

Sends an extended command to the location subsystem. This API uses an asynchronous callback to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.sendCommand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagersendcommand).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| command | [LocationCommand](#locationcommanddeprecated) | Yes | Extended command (string) to be sent. |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. The value **true** indicates that the operation is successful, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
let requestInfo:geolocation.LocationCommand = {'scenario': 0x301, 'command': "command_1"};
geolocation.sendCommand(requestInfo, (err, result) => {
    if (err) {
        console.info('sendCommand: err=' + JSON.stringify(err));
    }
    if (result) {
        console.info('sendCommand: result=' + JSON.stringify(result));
    }
});
```

#### geolocation.sendCommand(deprecated)

sendCommand(command: LocationCommand): Promise<boolean>

Sends an extended command to the location subsystem. This API uses a promise to return the result.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.sendCommand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagersendcommand).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| command | [LocationCommand](#locationcommanddeprecated) | Yes | Extended command (string) to be sent. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the operation is successful, and the value **false** indicates the opposite. |

**Example**

```
import geolocation from '@ohos.geolocation';
let requestInfo:geolocation.LocationCommand = {'scenario': 0x301, 'command': "command_1"};
geolocation.sendCommand(requestInfo).then((result) => {
    console.info('promise, sendCommand: ' + JSON.stringify(result));
});
```

#### ReverseGeoCodeRequest(deprecated)

Defines a reverse geocoding request.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.ReverseGeoCodeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#reversegeocoderequest).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| locale | string | No | Yes | Language used for the location description. **zh** indicates Chinese, and **en** indicates English. |
| latitude | number | No | No | Latitude information. A positive value indicates north latitude, and a negative value indicates south latitude. The value ranges from **-90** to **90**. |
| longitude | number | No | No | Longitude information. A positive value indicates east longitude , and a negative value indicates west longitude. The value ranges from **-180** to **180**. |
| maxItems | number | No | Yes | Maximum number of location records to be returned. The value must be greater than or equal to **0**. A value smaller than **10** is recommended. |

#### GeoCodeRequest(deprecated)

Defines a geocoding request.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.GeoCodeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geocoderequest).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| locale | string | No | Yes | Language used for the location description. **zh** indicates Chinese, and **en** indicates English. |
| description | string | No | No | Location description, for example, **No. xx, xx Road, Pudong New District, Shanghai**. |
| maxItems | number | No | Yes | Maximum number of location records to be returned. The value must be greater than or equal to **0**. A value smaller than **10** is recommended. |
| minLatitude | number | No | Yes | Minimum latitude. This parameter is used with **minLongitude**, **maxLatitude**, and **maxLongitude** to specify the latitude and longitude ranges. The value ranges from **-90** to **90**. |
| minLongitude | number | No | Yes | Minimum longitude. The value ranges from **-180** to **180**. |
| maxLatitude | number | No | Yes | Maximum latitude. The value ranges from **-90** to **90**. |
| maxLongitude | number | No | Yes | Maximum longitude. The value ranges from **-180** to **180**. |

#### GeoAddress(deprecated)

Geocoding address information.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.GeoAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geoaddress).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geocoder

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| latitude7+ | number | No | Yes | Latitude information. A positive value indicates north latitude, and a negative value indicates south latitude. The value ranges from **-90** to **90**. |
| longitude7+ | number | No | Yes | Longitude information. A positive value indicates east longitude , and a negative value indicates west longitude. The value ranges from **-180** to **180**. |
| locale7+ | string | No | Yes | Language used for the location description. **zh** indicates Chinese, and **en** indicates English. |
| placeName7+ | string | No | Yes | Landmark of the location. |
| countryCode7+ | string | No | Yes | Country code. |
| countryName7+ | string | No | Yes | Country name. |
| administrativeArea7+ | string | No | Yes | Administrative region name. |
| subAdministrativeArea7+ | string | No | Yes | Sub-administrative region name. |
| locality7+ | string | No | Yes | Locality information. |
| subLocality7+ | string | No | Yes | Sub-locality information. |
| roadName7+ | string | No | Yes | Road name. |
| subRoadName7+ | string | No | Yes | Auxiliary road information. |
| premises7+ | string | No | Yes | House information. |
| postalCode7+ | string | No | Yes | Postal code. |
| phoneNumber7+ | string | No | Yes | Phone number. |
| addressUrl7+ | string | No | Yes | Website URL. |
| descriptions7+ | Array<string> | No | Yes | Additional descriptions. |
| descriptionsSize7+ | number | No | Yes | Total number of additional descriptions. The value must be greater than or equal to **0**. A value smaller than **10** is recommended. |

#### LocationRequest(deprecated)

Defines a location request.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.LocationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#locationrequest).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| priority | [LocationRequestPriority](#locationrequestprioritydeprecated) | No | Yes | Priority of the location request. For details about the value range, see [LocationRequestPriority](#locationrequestprioritydeprecated). |
| scenario | [LocationRequestScenario](#locationrequestscenariodeprecated) | No | Yes | Scenario of the location request. For details about the value range, see [LocationRequestScenario](#locationrequestscenariodeprecated). |
| timeInterval | number | No | Yes | Time interval at which location information is reported, in seconds. The value must be greater than **0**. |
| distanceInterval | number | No | Yes | Distance interval at which location information is reported. The value must be greater than **0**, in meters. |
| maxAccuracy | number | No | Yes | Location accuracy, in meters. This parameter is valid only when the precise location function is enabled (both the **ohos.permission.APPROXIMATELY_LOCATION** and **ohos.permission.LOCATION** permissions are granted), and is invalid when the approximate location function is enabled (only the **ohos.permission.APPROXIMATELY_LOCATION** permission is enabled). The specified value must be greater than or equal to **0**. The default value is **0**. If **scenario** is set to **NAVIGATION**, **TRAJECTORY_TRACKING**, or **CAR_HAILING** or **priority** is set to **ACCURACY**, you are advised to set **maxAccuracy** to a value greater than **10**. If scenario is set to **DAILY_LIFE_SERVICE** or **NO_POWER** or **priority** is set to **LOW_POWER** or **FIRST_FIX**, you are advised to set **maxAccuracy** to a value greater than **100**. |

#### CurrentLocationRequest(deprecated)

Defines a location request.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.CurrentLocationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#currentlocationrequest).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| priority | [LocationRequestPriority](#locationrequestprioritydeprecated) | No | Yes | Priority of the location request. For details about the value range, see [LocationRequestPriority](#locationrequestprioritydeprecated). |
| scenario | [LocationRequestScenario](#locationrequestscenariodeprecated) | No | Yes | Scenario of the location request. For details about the value range, see [LocationRequestScenario](#locationrequestscenariodeprecated). |
| maxAccuracy | number | No | Yes | Location accuracy, in meters. This parameter is valid only when the precise location function is enabled (both the **ohos.permission.APPROXIMATELY_LOCATION** and **ohos.permission.LOCATION** permissions are granted), and is invalid when the approximate location function is enabled (only the **ohos.permission.APPROXIMATELY_LOCATION** permission is enabled). The specified value must be greater than or equal to **0**. The default value is **0**. If **scenario** is set to **NAVIGATION**, **TRAJECTORY_TRACKING**, or **CAR_HAILING** or **priority** is set to **ACCURACY**, you are advised to set **maxAccuracy** to a value greater than **10**. If scenario is set to **DAILY_LIFE_SERVICE** or **NO_POWER** or **priority** is set to **LOW_POWER** or **FIRST_FIX**, you are advised to set **maxAccuracy** to a value greater than **100**. |
| timeoutMs | number | No | Yes | Timeout duration, in milliseconds. The minimum value is **1000**. The value must be greater than or equal to **1000**. |

#### SatelliteStatusInfo(deprecated)

Defines the satellite status information.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.SatelliteStatusInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#satellitestatusinfo).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| satellitesNumber | number | No | No | Number of satellites. The value must be greater than or equal to **0**. |
| satelliteIds | Array<number> | No | No | Array of satellite IDs. The value must be greater than or equal to **0**. |
| carrierToNoiseDensitys | Array<number> | No | No | Carrier-to-noise density ratio, that is, **cn0**. The value must be greater than **0**. |
| altitudes | Array<number> | No | No | Satellite altitude angle information. The value ranges from **-90** to **90**, in degrees. |
| azimuths | Array<number> | No | No | Azimuth information. The value ranges from **0** to **360**, in degrees. |
| carrierFrequencies | Array<number> | No | No | Carrier frequency. The value must be greater than or equal to **0**, in Hz. |

#### CachedGnssLocationsRequest(deprecated)

Represents a request for reporting cached GNSS locations.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.CachedGnssLocationsRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#cachedgnsslocationsrequest).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Gnss

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| reportingPeriodSec | number | No | No | Interval for reporting the cached GNSS locations, in milliseconds. The value must be greater than **0**. |
| wakeUpCacheQueueFull | boolean | No | No | **true**: reports the cached GNSS locations to the application when the cache queue is full. **false**: discards the cached GNSS locations when the cache queue is full. |

#### Geofence(deprecated)

Defines a GNSS geofence. Currently, only circular geofences are supported.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.Geofence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geofence).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geofence

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| latitude | number | No | No | Latitude information. The value ranges from **-90** to **90**. |
| longitude | number | No | No | Longitude information. The value ranges from **-180** to **180**. |
| radius | number | No | No | Radius of a circular geofence. The value must be greater than **0**, in meters. |
| expiration | number | No | No | Expiration period of a geofence, in milliseconds. The value must be greater than **0**. |

#### GeofenceRequest(deprecated)

Defines a geofence request.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.GeofenceRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geofencerequest).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Geofence

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| priority | [LocationRequestPriority](#locationrequestprioritydeprecated) | No | No | Priority of the location information. |
| scenario | [LocationRequestScenario](#locationrequestscenariodeprecated) | No | No | Location scenario. |
| geofence | [Geofence](#geofencedeprecated) | No | No | Geofence information. |

#### LocationCommand(deprecated)

Defines a location command.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.LocationCommand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#locationcommand).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scenario | [LocationRequestScenario](#locationrequestscenariodeprecated) | No | No | Location scenario. |
| command | string | No | No | Extended command, in the string format. |

#### Location(deprecated)

Defines location information.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#location).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| latitude7+ | number | No | No | Latitude information. A positive value indicates north latitude, and a negative value indicates south latitude. The value ranges from **-90** to **90**. |
| longitude7+ | number | No | No | Longitude information. A positive value indicates east longitude , and a negative value indicates west longitude. The value ranges from **-180** to **180**. |
| altitude7+ | number | No | No | Location altitude, in meters. |
| accuracy7+ | number | No | No | Location accuracy, in meters. |
| speed7+ | number | No | No | Speed, in m/s. |
| timeStamp7+ | number | No | No | Location timestamp in the UTC format. |
| direction7+ | number | No | No | Direction information. The value ranges from **0** to **360**, in degrees. |
| timeSinceBoot7+ | number | No | No | Location timestamp since boot. |
| additions7+ | Array<string> | No | Yes | Additional description. |
| additionSize7+ | number | No | Yes | Number of additional descriptions. The value must be greater than or equal to **0**. |

#### LocationPrivacyType(deprecated)

Defines the privacy statement type.

This API is supported since API version 8.

This API is deprecated since API version 9. You are advised to use **geoLocationManager.LocationPrivacyType**, which is available only for system applications.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Value | Description |
| --- | --- | --- |
| OTHERS | 0 | Other scenarios. Reserved field. |
| STARTUP | 1 | Privacy statement displayed in the startup wizard. |
| CORE_LOCATION | 2 | Privacy statement displayed when enabling the location service. |

#### LocationRequestPriority(deprecated)

Sets the priority of a location request.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.LocationRequestPriority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#locationrequestpriority).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Value | Description |
| --- | --- | --- |
| UNSET | 0x200 | Priority unspecified. If this option is used, [LocationRequestPriority](#locationrequestprioritydeprecated) is invalid. |
| ACCURACY | 0x201 | Location accuracy preferred. This policy mainly uses the GNSS positioning technology. In an open area, the technology can achieve the meter-level location accuracy, depending on the hardware performance of the device. However, in a shielded environment, the location accuracy may significantly decrease. |
| LOW_POWER | 0x202 | Power efficiency preferred. This policy mainly uses the base station positioning, WLAN positioning, and Bluetooth positioning technologies to obtain device location in both indoor and outdoor scenarios. The location accuracy depends on the distribution of surrounding base stations, visible WLANs, and Bluetooth devices and therefore may fluctuate greatly. This policy is recommended and can reduce power consumption when your application does not require high location accuracy or when base stations, visible WLANs, and Bluetooth devices are densely distributed. |
| FIRST_FIX | 0x203 | Fast location preferred. Use this option if you want to obtain a location as fast as possible. This policy uses the GNSS positioning, base station positioning, WLAN positioning, and Bluetooth positioning technologies simultaneously to obtain the device location in both the indoor and outdoor scenarios. When all positioning technologies provide a location result, the system provides the most accurate location result for your application. It can lead to significant hardware resource consumption and power consumption. |

#### LocationRequestScenario(deprecated)

Defines the location scenario in a location request.

This API is deprecated since API version 9. You are advised to use [geoLocationManager.LocationRequestScenario](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#locationrequestscenario).

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Value | Description |
| --- | --- | --- |
| UNSET | 0x300 | Scenario unspecified. If this option is used, [LocationRequestScenario](#locationrequestscenariodeprecated) is invalid. |
| NAVIGATION | 0x301 | Navigation scenario. This option is applicable when your application needs to obtain the real-time location of a mobile device outdoors, such as navigation for driving or walking. In this scenario, GNSS positioning is used to provide location services to ensure the optimal location accuracy of the system. The location result is reported at a minimum interval of 1 second by default. |
| TRAJECTORY_TRACKING | 0x302 | Trajectory tracking scenario. This option is applicable when your application needs to record user trajectories, for example, the track recording function of sports applications. In this scenario, the GNSS positioning technology is mainly used to ensure the location accuracy. The location result is reported at a minimum interval of 1 second by default. |
| CAR_HAILING | 0x303 | Ride hailing scenario. This option is applicable when your application needs to obtain the current location of a user who is hailing a taxi. The location result is reported at a minimum interval of 1 second by default. |
| DAILY_LIFE_SERVICE | 0x304 | Daily life service scenario. This option is applicable when your application only needs the approximate user location for recommendations and push notifications in scenarios such as when the user is browsing news, shopping online, and ordering food. The location result is reported at a minimum interval of 1 second by default. |
| NO_POWER | 0x305 | Indicates a no-power-consumption scenario. In this scenario, positioning is not actively triggered, and the location is returned to the current application only when other applications perform positioning. |

#### GeoLocationErrorCode(deprecated)

Enumerates error codes of the location service.

This API is deprecated since API version 9. You are advised to use [Location Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-geolocationmanager) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Location.Location.Core

| Name | Value | Description |
| --- | --- | --- |
| INPUT_PARAMS_ERROR7+ | 101 | Incorrect input parameters. |
| REVERSE_GEOCODE_ERROR7+ | 102 | Failed to call the reverse geocoding API. |
| GEOCODE_ERROR7+ | 103 | Failed to call the geocoding API. |
| LOCATOR_ERROR7+ | 104 | Failed to obtain the location. |
| LOCATION_SWITCH_ERROR7+ | 105 | Failed to change the location service switch. |
| LAST_KNOWN_LOCATION_ERROR7+ | 106 | Failed to obtain the previous location. |
| LOCATION_REQUEST_TIMEOUT_ERROR7+ | 107 | Failed to obtain the location within the specified time. |
