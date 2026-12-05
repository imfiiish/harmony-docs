---
title: "Distance Calculation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-calculate-distance
fileName: map-calculate-distance
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Calculation Tools"
updated: "2026-12-02 11:48:45"
---
# Distance Calculation

#### Use Cases

This tool calculates the straight-line distance in meters between two points based on their longitude and latitude coordinates specified by the user.

#### API Description

The following table describes APIs for distance calculation, which are mainly provided by the [calculateDistance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#calculatedistance) method in the [map](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-module-desc) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#calculatedistance).

| API | Description |
| --- | --- |
| [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng) | Longitude-latitude object. |
| [calculateDistance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#calculatedistance)(from: [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng), to: [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng)): number | Calculates the distance between coordinate points. |

#### Development Procedure

1. Import required modules.
  ```
  import { map, mapCommon } from '@kit.MapKit';
  ```
2. Initialize the coordinates to be calculated and call the [calculateDistance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#calculatedistance) method to calculate the distance.
  ```
  let fromLatLng: mapCommon.LatLng = {
    latitude: 38,
    longitude: 118
  };
  let toLatLng: mapCommon.LatLng = {
    latitude: 39,
    longitude: 119
  };
  // Calculate the distance between coordinate points.
  let distance = map.calculateDistance(fromLatLng, toLatLng);
  ```
