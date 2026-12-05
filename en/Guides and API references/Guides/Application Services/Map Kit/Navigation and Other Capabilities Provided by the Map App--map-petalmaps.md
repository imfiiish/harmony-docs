---
title: "Navigation and Other Capabilities Provided by the Map App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-petalmaps
fileName: map-petalmaps
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit"
updated: "2026-12-02 11:48:25"
---
# Navigation and Other Capabilities Provided by the Map App

#### Use Cases

Starting from 5.0.3(15), the following functions are supported: opening the map app home screen, as well as launching the map app for place search, place details viewing, route planning, and navigation. Starting from 6.0.1(21), the function of initiating ride hailing in the map app is supported. Starting from 6.1.1(24), the destination description is supported when a user launches the map app to view place details, and the offline map management screen of the map app can be opened.

This section describes how to implement the following capabilities:

- Opening the home screen of the map app
- Launching the map app for place search
- Launching the map app to view place details
- Launching the map app to plan routes
- Launching the map app for navigation
- Launching the map app for ride hailing
- Opening the offline map management screen of the map app

#### API Description

The map app functions are called using the [openMapHomePage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaphomepage), [openMapTextSearch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaptextsearch), [openMapPoiDetail](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmappoidetail), [openMapRoutePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaprouteplan), [openMapNavi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmapnavi), [openMapTaxi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaptaxi), and [openMapOfflineDataManagement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmapofflinedatamanagement) APIs in the [petalMaps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps).

| API Description | Description |
| --- | --- |
| [TextSearchParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#textsearchparams) | Parameters for text search. |
| [PoiDetailParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#poidetailparams) | Parameters for POI details. |
| [RoutePlanParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#routeplanparams) | Parameters for route planning. |
| [NaviParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#naviparams) | Parameters for navigation. |
| [TaxiParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#taxiparams) | Parameters for ride hailing. |
| [OfflineDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#offlinedataparams) | Parameters for offline map management. |
| [openMapHomePage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaphomepage)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context)): Promise<void> | Opens the home screen of the map app. |
| [openMapTextSearch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaptextsearch)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), textSearchParams: [TextSearchParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#textsearchparams)): Promise<void> | Launches the map app for place search. |
| [openMapPoiDetail](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmappoidetail)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), poiDetailParams: [PoiDetailParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#poidetailparams)): Promise<void> | Launches the map app to view place details. |
| [openMapRoutePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaprouteplan)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), routePlanParams: [RoutePlanParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#routeplanparams)): Promise<void> | Launches the map app to plan routes. |
| [openMapNavi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmapnavi)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), naviParams: [NaviParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#naviparams)): Promise<void> | Launches the map app for navigation. |
| [openMapTaxi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaptaxi)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), taxiParams: [TaxiParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#taxiparams)): Promise<void> | Opens the ride hailing screen of the map app. |
| [openMapOfflineDataManagement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmapofflinedatamanagement)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), offlineDataParams: [OfflineDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#offlinedataparams)): Promise<void> | Opens the offline map management screen of the map app. |

#### Coordinate Systems Used by the Map App

Sites in the Chinese mainland, Hong Kong (China), and Macao (China) use the GCJ02 coordinate system, and sites in Taiwan (China) use the WGS84 coordinate system.

Sites outside China use the WGS84 coordinate system. For details about coordinate conversion, please refer to [Coordinate Rectification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-convert-coordinate).

#### Development Procedure

Import required modules.

```
import { petalMaps } from '@kit.MapKit';
import { mapCommon } from '@kit.MapKit';
```

#### Opening the Home Screen of the Map App

Call [openMapHomePage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaphomepage) to open the home screen of the map app.

```
try {
  await petalMaps.openMapHomePage(this.getUIContext().getHostContext());
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**Figure 1** Opening the home screen of the map app

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/MbVgBr4xQ0imeEsg9SZLqQ/en-us_image_0000002828550421.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=E59B48F653AC3C7615D782E035E3E9B1557410DC825B2419776B0A1298A1C405)

#### Launching the Map App for Place Search

Call [openMapTextSearch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaptextsearch) and pass in the search target name to launch the map app for place search.

```
try {
  let params: petalMaps.TextSearchParams = {
    destinationName: 'Cloud Park'
  };
  await petalMaps.openMapTextSearch(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**Figure 2** Launching the map app for place search

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/oEadSIzbRVq4l-LDcR_d9A/en-us_image_0000002828670353.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B877FE93988F5F559A3C2D96AB67CAB7C6CBC64E47784FB5319E77F18E7911F)

#### Launching the Map App to View Place Details

Call [openMapPoiDetail](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmappoidetail) and pass in the longitude and latitude of a place to launch the map app to view details of the place.

```
try {
  let params: petalMaps.PoiDetailParams = {
    destinationPosition: {
      latitude: 31.968789,
      longitude: 118.798537
    },
    destinationName: 'Marker',
    zoom: 17,
    coordinateType: mapCommon.CoordinateType.GCJ02,
    destinationAddress: 'This is the demo address.'
  };
  await petalMaps.openMapPoiDetail(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**Figure 3** Launching the map app to view place details

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/2dfvV0ANSjycHEAgdtR1WQ/en-us_image_0000002800270464.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEFFD9045E92BC073F43AE1FFABBC9394FDCBC32DF7837D38999AA782D89064E)

#### Launching the Map App to Plan Routes

Call [openMapRoutePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmaprouteplan) and pass in the longitude and latitude of a destination to launch the map app to plan routes.

```
try {
  let params: petalMaps.RoutePlanParams = {
    destinationPosition: {
      latitude: 31.983015468224288,
      longitude: 118.78058590757131
    }
  };
  await petalMaps.openMapRoutePlan(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**Figure 4** Launching the map app to plan routes

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/sB0AQjgWS1qSfsU4Ht0Tfg/en-us_image_0000002800110528.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B62A08F3BA997EB1D74EED24968832D5FE6F1E7812ACE1CF0D27697B487943C)

#### Launching the Map App for Navigation

Call [openMapNavi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmapnavi) and pass in the longitude and latitude of a destination to launch the map app for navigation.

```
try {
  let params: petalMaps.NaviParams = {
    destinationPosition: {
      latitude: 31.983015468224288,
      longitude: 118.78058590757131
    }
  };
  await petalMaps.openMapNavi(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**Figure 5** Launching the map app for navigation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/hH2ON6JeQtiTBgo1A6CKOg/en-us_image_0000002828550423.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA4E5E55691FD3B049C37D6357657E0205633C24B32E706AC88C6F2B043E77E5)

#### Opening the Offline Map Management Screen of the Map App

Call [openMapOfflineDataManagement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-petal-maps#openmapofflinedatamanagement) and pass in the offline map management parameters to open the offline map management screen of the map app.

```
try {
  // Open the offline map management screen of the map app on the watch.
  let params: petalMaps.OfflineDataParams = {
    scenarios: 'WATCH',
    // Set of recommended regions for offline map download.
    recommendedRegionIds: ['1026355368865976081']
  };
  await petalMaps.openMapOfflineDataManagement(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}

try {
  // Open the offline map management screen of the map app on the phone.
  let params: petalMaps.OfflineDataParams = {
    scenarios: 'PHONE',
    // Set of recommended regions for offline map download.
    recommendedRegionIds: ['1026355368865976081']
  };
  await petalMaps.openMapOfflineDataManagement(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}

try {
  // Open the navigation voice management screen of the map app.
  let params: petalMaps.OfflineDataParams = {
    scenarios: 'VOICE'
  };
  await petalMaps.openMapOfflineDataManagement(this.getUIContext().getHostContext(), params);
} catch (e) {
  console.error(`code:${e.code}, message:${e.message}`);
}
```

**Figure 7** Opening the offline map management screen of the map app on the watch

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/yXk4yoSCRPykbSMF3u9Ukw/en-us_image_0000002828670355.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D634F4AC087E7FBB7C4900A5EA1E8C1164A06F8CB588ACE0FF25FD4A22E1EDA)

**Figure 8** Opening the offline map management screen of the map app on the phone

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/gc4x_LNORgmQrOgtsZKTkg/en-us_image_0000002800270466.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=64DEC694A17F697389D9DE39C9F166CFA41D044EAC8AFCCB396E0153B12FA002)

**Figure 9** Opening the navigation voice management screen of the map app

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/ze4mj_yzQESaYhBL4ApqIA/en-us_image_0000002800110530.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F0F37FE31A134E0FD4DCA3503E1582E6486D8A540804F9B1BA11735F3D741A2)
