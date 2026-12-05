---
title: "Coordinate Rectification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-convert-coordinate
fileName: map-convert-coordinate
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Calculation Tools"
updated: "2026-12-02 11:48:34"
---
# Coordinate Rectification

#### Introduction to Coordinate Systems

The Huawei map involves the following coordinate systems:

- WGS84: a geodetic coordinate system, which is widely used in the Global Positioning System (GPS).
- GCJ02: a coordinate system for the geographic information system developed by the State Bureau of Surveying and Mapping of China. It is an encrypted WGS84 coordinate system.

#### Coordinate Systems Used by the Huawei Map

Sites in the Chinese mainland, Hong Kong (China), and Macao (China) use the GCJ02 coordinate system, and sites in Taiwan (China) and outside China use the WGS84 coordinate system.

#### Use Cases

Map Kit uses the GCJ02 coordinate system for the Chinese mainland, Hong Kong (China), and Macao (China). Directly overlaying WGS84 coordinates on a map using the GCJ02 coordinate system will result in positional offsets due to difference in coordinate values. Therefore, to properly use Map Kit services in the Chinese mainland, Hong Kong (China), and Macao (China), WGS84 coordinates must be converted to GCJ02 coordinates first.

#### API Description

The following table describes APIs for coordinate rectification, which are mainly provided by the [convertCoordinateSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#convertcoordinatesync) and [rectifyCoordinate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#rectifycoordinate) methods in the [map](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-module-desc) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#convertcoordinatesync).

| API | Description |
| --- | --- |
| [mapCommon.CoordinateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#coordinatetype) | Coordinate system type. |
| [convertCoordinateSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#convertcoordinatesync)(fromType: [mapCommon.CoordinateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#coordinatetype), toType: [mapCommon.CoordinateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#coordinatetype), location: [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng)): [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng) | Converts WGS84 coordinates to GCJ02 coordinates. |
| [rectifyCoordinate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#rectifycoordinate)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), locations: Array<[mapCommon.CoordinateLatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#coordinatelatlng)>): Promise<Array<[mapCommon.CoordinateLatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#coordinatelatlng)>> | Performs coordinate rectification. |
| [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng) | Longitude-latitude object. |

#### Development Procedure

Import required modules.

```
import { map, mapCommon } from '@kit.MapKit';
```

#### Coordinate Rectification

The [rectifyCoordinate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#rectifycoordinate) API checks whether rectification is required based on the input coordinates, input coordinate system, and current routing location. If yes, this API returns the rectified coordinate system and coordinates.

- The [rectifyCoordinate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#rectifycoordinate) API is solely designed to address the display offset of original coordinates on a Huawei map.
- The [rectifyCoordinate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#rectifycoordinate) API supports only conversion from WGS84 coordinates to GCJ02 coordinates.

```
let locations: Array<mapCommon.CoordinateLatLng> = [
  {
    // Enter coordinates of Hong Kong (China) and the WGS84 coordinate system. If the current map site uses the GCJ02 coordinate system, the GCJ02 coordinate system and the coordinates converted from WGS84 to GCJ02 are returned.
    coordinateType: mapCommon.CoordinateType.WGS84,
    location: {
      latitude: 22.280556,
      longitude: 114.984000
    }
  }
];
// The method containing await needs to use the async keyword.
let arr: Array<mapCommon.CoordinateLatLng> = await map.rectifyCoordinate(this.getUIContext().getHostContext(), locations);
```

#### Coordinate Conversion

Initialize the coordinates to be converted and call the [convertCoordinateSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#convertcoordinatesync) method to convert the coordinates.

```
let wgs84Position: mapCommon.LatLng = {
  latitude: 30,
  longitude: 118
};
// Convert the longitude-latitude coordinates.
let gcj02Position: mapCommon.LatLng =
  map.convertCoordinateSync(mapCommon.CoordinateType.WGS84, mapCommon.CoordinateType.GCJ02, wgs84Position);
```
