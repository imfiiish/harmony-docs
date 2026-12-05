---
title: "Travel Route Planning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-navi-routes
fileName: map-navi-routes
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Route Planning"
updated: "2026-12-02 11:48:33"
---
# Travel Route Planning

#### Use Cases

Starting from 5.1.1(19), the transit route planning function is supported.

This capability plans driving, walking, cycling, and transit routes between two places. Driving route planning supports waypoint adding.

#### API Description

The following table describes APIs for route planning, which are mainly provided by methods in the [navi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api).

| API | Description |
| --- | --- |
| [getDrivingRoutes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#getdrivingroutes)(params: [DrivingRouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#drivingrouteparams)): Promise<[RouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeresult)> | Plans driving routes. |
| [getDrivingRoutes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#getdrivingroutes-1)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), params: [DrivingRouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#drivingrouteparams)): Promise<[RouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeresult)> | Plans driving routes. The context can be passed. |
| [getWalkingRoutes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#getwalkingroutes)(params: [RouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeparams)): Promise<[RouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeresult)> | Plans walking routes. |
| [getWalkingRoutes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#getwalkingroutes-1)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), params: [RouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeparams)): Promise<[RouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeresult)> | Plans walking routes. The context can be passed. |
| [getCyclingRoutes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#getcyclingroutes)(params: [RouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeparams)): Promise<[RouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeresult)> | Plans cycling routes. |
| [getCyclingRoutes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#getcyclingroutes-1)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), params: [RouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeparams)): Promise<[RouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeresult)> | Plans cycling routes. The context can be passed. |
| [getTransitRoutes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#gettransitroutes)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), params: [TransitRouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#transitrouteparams)): Promise<[TransitRouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#transitrouteresult)> | Plans transit routes. The context can be passed. |
| [DrivingRouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#drivingrouteparams) | Parameters for planning driving routes. |
| [RouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeparams) | Parameters for planning walking and cycling routes. |
| [TransitRouteParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#transitrouteparams) | Parameters for planning transit routes. |
| [RouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#routeresult) | Route planning result. |
| [TransitRouteResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-navi-api#transitrouteresult) | Transit route planning result. |

#### Development Procedure

Import required modules.

```
import { navi } from '@kit.MapKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### Driving Route Planning

This capability plans driving routes between the departure place and destination based on their coordinates. This capability can:

- Return up to 3 routes for a request.
- Support up to 5 waypoints.
- Support future travel planning.
- Plan routes based on real-time traffic conditions.
- Support route preferences, for example, taking the least time, avoiding toll roads, avoiding highways, and taking the shortest distance.

```
async testDrivingRoutes() {
  let params: navi.DrivingRouteParams = {
    // Longitude and latitude of the departure place.
    origins: [{
      latitude: 31.982129213545843,
      longitude: 120.27745557768591
    }],
    // Longitude and latitude of the destination.
    destination: {
      latitude: 31.986129213545843,
      longitude: 120.32745557768591
    },
    // Waypoints on the route.
    waypoints: [{
      latitude: 31.967236140819114,
      longitude: 120.27142088866847
    }, {
      latitude: 31.972868002238872,
      longitude: 120.2943211817165
    }, {
      latitude: 31.98469327973332,
      longitude: 120.29101107384068
    }],
    language: 'zh_CN'
  };
  try {
    const result = await navi.getDrivingRoutes(params);
    console.info(`Succeeded in getting driving routes. result is ${JSON.stringify(result)}`);
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed in getting driving routes. Code is ${err.code}, message is ${err.message}`);
  }
}
```

#### Walking Route Planning

This capability plans walking routes between the departure place and destination based on their coordinates. This capability can:

- Plan walking routes within a straight-line distance of 150 kilometers.
- Take travel policies (such as taking the least time or avoiding ferries) into consideration for route planning.

```
async testWalkingRoutes() {
  let params: navi.RouteParams = {
    // Longitude and latitude of the departure place.
    origins: [{
      latitude: 39.992281,
      longitude: 116.31088
    }, {
      latitude: 39.996,
      longitude: 116.311
    }],
    // Longitude and latitude of the destination.
    destination: {
      latitude: 39.94,
      longitude: 116.311
    },
    language: 'zh_CN'
  };
  try {
    const result = await navi.getWalkingRoutes(params);
    console.info(`Succeeded in getting walking routes. result is ${JSON.stringify(result)}`);
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed in getting walking routes. Code is ${err.code}, message is ${err.message}`);
  }
}
```

#### Cycling Route Planning

This capability plans cycling routes between the departure place and destination based on their coordinates. This capability can:

- Plan cycling routes within a straight-line distance of 500 kilometers.
- Take travel policies (such as taking the least time or avoiding ferries) into consideration for route planning.

```
async testCyclingRoutes() {
  let params: navi.RouteParams = {
    // Longitude and latitude of the departure place.
    origins: [{
      latitude: 31.9844102,
      longitude: 118.7662537
    }],
    // Longitude and latitude of the destination.
    destination: {
      latitude: 31.9874102,
      longitude: 118.7362537
    },
    language: 'zh_CN'
  };
  try {
    const result = await navi.getCyclingRoutes(params);
    console.info(`Succeeded in getting cycling routes. result is ${JSON.stringify(result)}`);
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed in getting cycling routes. Code is ${err.code}, message is ${err.message}`);
  }
}
```

#### Transit Route Planning

This capability plans transit routes between the departure place and destination based on their coordinates. This capability is available only in the Chinese mainland.

```
async testGetTransitRoutes() {
  let params: navi.TransitRouteParams = {
    // Longitude and latitude of the departure place.
    origin: {
      latitude: 39.921619,
      longitude: 116.356587
    },
    // Longitude and latitude of the destination.
    destination: {
      latitude: 39.94161,
      longitude: 116.353621
    },
    // Set the departure time to the current time (unit: s).
    departureTime: new Date().getTime() / 1000
  };
  try {
    const result = await navi.getTransitRoutes(this.getUIContext().getHostContext(), params);
    console.info(`Succeeded in getting transit routes. result is ${JSON.stringify(result)}`);
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed in getting transit routes. Code is ${err.code}, message is ${err.message}`);
  }
}
```
