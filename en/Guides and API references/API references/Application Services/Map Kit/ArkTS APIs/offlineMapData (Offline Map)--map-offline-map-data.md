---
title: "offlineMapData (Offline Map)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-offline-map-data
fileName: map-offline-map-data
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs"
updated: "2026-12-02 11:55:06"
---
# offlineMapData (Offline Map)

This module provides the function of obtaining an offline map.

**Since:** 26.0.0

#### Modules to Import

```
import { offlineMapData } from '@kit.MapKit';
```

#### getRecommendedCityIdsByLatLngs

getRecommendedCityIdsByLatLngs(context: common.Context, latlngs: mapCommon.LatLng[]): Promise<string[]>

Queries undownloaded offline map regions on the device based on the longitude and latitude array. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Map.Core.OfflineMapData

**Since:** 26.0.0

**Parameters:**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context. |
| latlngs | [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng)[] | Yes | Longitude and latitude array, with a maximum length of 20. If an invalid value is passed, an empty array **[]** is returned. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<string[]> | Promise used to return the recommended region list array. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-map).

| ID | Error Message |
| --- | --- |
| 1002600001 | System internal error. |
| 1002600004 | The Map permission is not enabled. |

**Example:**

```
// Longitude and latitude array.
let latLngArr: mapCommon.LatLng[] = [
  { latitude: 49.5, longitude: 3.5 },
  { latitude: 49.5, longitude: 4.5 },
  { latitude: 50.5, longitude: 4.5 },
  { latitude: 51.5, longitude: 4.5 }];
let resArray: string[] = await offlineMapData.getRecommendedCityIdsByLatLngs(this.getUIContext().getHostContext(), latLngArr);
```
