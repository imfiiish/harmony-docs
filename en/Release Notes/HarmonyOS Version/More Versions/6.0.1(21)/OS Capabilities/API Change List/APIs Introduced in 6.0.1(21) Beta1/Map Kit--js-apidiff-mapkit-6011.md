---
title: "Map Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mapkit-6011
fileName: js-apidiff-mapkit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# Map Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: petalMaps; API declaration: function openMapTaxi(context: common.Context, taxiParams: TaxiParams): Promise<void>; Difference: function openMapTaxi(context: common.Context, taxiParams: TaxiParams): Promise<void>; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: VehicleType; API declaration: TRANSIT = 3 Difference: TRANSIT = 3 | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: petalMaps; API declaration: interface TaxiParams Difference: interface TaxiParams | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: TaxiParams; API declaration: originPosition?: mapCommon.LatLng; Difference: originPosition?: mapCommon.LatLng; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: TaxiParams; API declaration: originName?: string; Difference: originName?: string; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: TaxiParams; API declaration: originPoiId?: string; Difference: originPoiId?: string; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: TaxiParams; API declaration: destinationPosition: mapCommon.LatLng; Difference: destinationPosition: mapCommon.LatLng; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: TaxiParams; API declaration: destinationName?: string; Difference: destinationName?: string; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: TaxiParams; API declaration: destinationPoiId?: string; Difference: destinationPoiId?: string; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: TaxiParams; API declaration: coordinateType?: mapCommon.CoordinateType; Difference: coordinateType?: mapCommon.CoordinateType; | api/@hms.core.map.petalMaps.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: changeMyLocationLayerOrder(isBelow: boolean): void; Difference: changeMyLocationLayerOrder(isBelow: boolean): void; | api/@hms.core.map.map.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PoiDetailParams; API declaration: zoom?: number; Difference: zoom?: number; | api/@hms.core.map.petalMaps.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PoiDetailParams; API declaration: coordinateType?: mapCommon.CoordinateType; Difference: coordinateType?: mapCommon.CoordinateType; | api/@hms.core.map.petalMaps.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: RoutePlanParams; API declaration: coordinateType?: mapCommon.CoordinateType; Difference: coordinateType?: mapCommon.CoordinateType; | api/@hms.core.map.petalMaps.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: NaviParams; API declaration: originPosition?: mapCommon.LatLng; Difference: originPosition?: mapCommon.LatLng; | api/@hms.core.map.petalMaps.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: NaviParams; API declaration: originName?: string; Difference: originName?: string; | api/@hms.core.map.petalMaps.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: NaviParams; API declaration: originPoiId?: string; Difference: originPoiId?: string; | api/@hms.core.map.petalMaps.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: NaviParams; API declaration: coordinateType?: mapCommon.CoordinateType; Difference: coordinateType?: mapCommon.CoordinateType; | api/@hms.core.map.petalMaps.d.ts |
