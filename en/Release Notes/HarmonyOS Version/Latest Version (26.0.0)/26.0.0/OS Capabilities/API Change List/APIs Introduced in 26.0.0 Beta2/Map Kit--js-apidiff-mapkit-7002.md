---
title: "Map Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mapkit-7002
fileName: js-apidiff-mapkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Map Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name：MapPolyline； API declaration：setCustomTextureIndexes(customTextureIndexes: number[]): Promise<void>; Difference：401 | Class Name：MapPolyline； API declaration：setCustomTextureIndexes(customTextureIndexes: number[]): Promise<void>; Difference：NA | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace offlineMapData Difference：declare namespace offlineMapData | api/@hms.core.map.offlineMapData.d.ts |
| API added | NA | Class Name：offlineMapData； API declaration：function getRecommendedCityIdsByLatLngs(context: common.Context, latlngs: mapCommon.LatLng[]): Promise<string[]>; Difference：function getRecommendedCityIdsByLatLngs(context: common.Context, latlngs: mapCommon.LatLng[]): Promise<string[]>; | api/@hms.core.map.offlineMapData.d.ts |
| API added | NA | Class Name：MapComponentController； API declaration：setSphereMapEnabled(enabled: boolean, params?: mapCommon.SphereParams): Promise<void>; Difference：setSphereMapEnabled(enabled: boolean, params?: mapCommon.SphereParams): Promise<void>; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapComponentController； API declaration：addSignalLine(signalParams: mapCommon.MapSignalParams): Promise<MapSignalLine>; Difference：addSignalLine(signalParams: mapCommon.MapSignalParams): Promise<MapSignalLine>; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapComponentController； API declaration：removeSignalLineCache(signalLineId?: string): void; Difference：removeSignalLineCache(signalLineId?: string): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapPolyline； API declaration：addLineText(lineText: mapCommon.LineText): void; Difference：addLineText(lineText: mapCommon.LineText): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapPolyline； API declaration：removeLineText(): void; Difference：removeLineText(): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：map； API declaration：interface MapSignalLine Difference：interface MapSignalLine | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapSignalLine； API declaration：setColors(colors: number[]): void; Difference：setColors(colors: number[]): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapSignalLine； API declaration：getColors(): number[]; Difference：getColors(): number[]; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapSignalLine； API declaration：setWidth(width: number): void; Difference：setWidth(width: number): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MapSignalLine； API declaration：getWidth(): number; Difference：getWidth(): number; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name：MyLocationDisplayType； API declaration：MAP_ROTATE = 5 Difference：MAP_ROTATE = 5 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：MyLocationDisplayType； API declaration：MAP_ROTATE_NO_CENTER = 6 Difference：MAP_ROTATE_NO_CENTER = 6 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：mapCommon； API declaration：interface SphereParams Difference：interface SphereParams | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：SphereParams； API declaration：sunLightEnabled?: boolean; Difference：sunLightEnabled?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：SphereParams； API declaration：cityLightEnabled?: boolean; Difference：cityLightEnabled?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：SphereParams； API declaration：animateDuration?: number; Difference：animateDuration?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：SphereParams； API declaration：backgroundImage?: ResourceStr \| image.PixelMap; Difference：backgroundImage?: ResourceStr \| image.PixelMap; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：SphereParams； API declaration：coverageImage?: ResourceStr \| image.PixelMap; Difference：coverageImage?: ResourceStr \| image.PixelMap; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：mapCommon； API declaration：interface LineText Difference：interface LineText | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：LineText； API declaration：lineNames: string[]; Difference：lineNames: string[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：LineText； API declaration：lineNameIndexes: number[]; Difference：lineNameIndexes: number[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：LineText； API declaration：nameOnRight?: boolean; Difference：nameOnRight?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：LineText； API declaration：color?: number; Difference：color?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：LineText； API declaration：fontSize?: number; Difference：fontSize?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：LineText； API declaration：strokeColor?: number; Difference：strokeColor?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：LineText； API declaration：fontStyle?: FontStyle; Difference：fontStyle?: FontStyle; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：mapCommon； API declaration：interface MapSignalParams Difference：interface MapSignalParams | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：MapSignalParams； API declaration：signalId: string; Difference：signalId: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：MapSignalParams； API declaration：points?: LatLng[]; Difference：points?: LatLng[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：MapSignalParams； API declaration：colors?: number[]; Difference：colors?: number[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：MapSignalParams； API declaration：width?: number; Difference：width?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name：MapSignalParams； API declaration：coordinateType?: CoordinateType; Difference：coordinateType?: CoordinateType; | api/@hms.core.map.mapCommon.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.core.map.offlineMapData.d.ts Difference：MapKit | api/@hms.core.map.offlineMapData.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：Projection； API declaration：fromScreenLocation(point: mapCommon.MapPoint): mapCommon.LatLng; Difference：fromScreenLocation(point: mapCommon.MapPoint): mapCommon.LatLng; | Class Name：Projection； API declaration：fromScreenLocation(point: mapCommon.MapPoint, altitude: number): mapCommon.LatLng; Difference：fromScreenLocation(point: mapCommon.MapPoint, altitude: number): mapCommon.LatLng; | api/@hms.core.map.map.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：Projection； API declaration：toScreenLocation(position: mapCommon.LatLng): mapCommon.MapPoint; Difference：toScreenLocation(position: mapCommon.LatLng): mapCommon.MapPoint; | Class Name：Projection； API declaration：toScreenLocation(position: mapCommon.LatLng, altitude: number): mapCommon.MapPoint; Difference：toScreenLocation(position: mapCommon.LatLng, altitude: number): mapCommon.MapPoint; | api/@hms.core.map.map.d.ts |
| Export symbol modified | Class Name：global； API declaration：export type customInfoWindowCallback = (markerDelegate: map.MarkerDelegate) => void; Difference：export type customInfoWindowCallback = (markerDelegate: map.MarkerDelegate) => void; | Class Name：global； API declaration：export { mapCommon, map, MapComponent, staticMap, site, navi, sceneMap, petalMaps, offlineMapData, customInfoWindowCallback }; Difference：export { mapCommon, map, MapComponent, staticMap, site, navi, sceneMap, petalMaps, offlineMapData, customInfoWindowCallback }; | kits/@kit.MapKit.d.ts |
