---
title: "Map Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mapkit-6111
fileName: js-apidiff-mapkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Map Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: MapEventManager; API declaration: onMarkerLongClick(callback: Callback<Marker>): void; Difference: onMarkerLongClick(callback: Callback<Marker>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MapEventManager; API declaration: offMarkerLongClick(callback?: Callback<Marker>): void; Difference: offMarkerLongClick(callback?: Callback<Marker>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MapEventManager; API declaration: onPoiLongClick(callback: Callback<mapCommon.Poi>): void; Difference: onPoiLongClick(callback: Callback<mapCommon.Poi>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MapEventManager; API declaration: offPoiLongClick(callback?: Callback<mapCommon.Poi>): void; Difference: offPoiLongClick(callback?: Callback<mapCommon.Poi>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MarkerOptions; API declaration: annotationBackgroundColor?: number; Difference: annotationBackgroundColor?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: tileDataReuse?: number[]; Difference: tileDataReuse?: number[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: petalMaps; API declaration: function openMapOfflineDataManagement(context: common.Context, offlineDataParams: OfflineDataParams): Promise<void>; Difference: function openMapOfflineDataManagement(context: common.Context, offlineDataParams: OfflineDataParams): Promise<void>; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: PoiDetailParams; API declaration: destinationAddress?: string; Difference: destinationAddress?: string; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: petalMaps; API declaration: interface OfflineDataParams Difference: interface OfflineDataParams | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: OfflineDataParams; API declaration: scenarios: string; Difference: scenarios: string; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: OfflineDataParams; API declaration: recommendedRegionIds?: string[]; Difference: recommendedRegionIds?: string[]; | api/@hms.core.map.petalMaps.d.ts |
| API added | NA | Class Name: DistrictSelectOptions; API declaration: maxAdminLevel?: number; Difference: maxAdminLevel?: number; | api/@hms.core.map.sceneMap.d.ts |
| API added | NA | Class Name: Site; API declaration: reliability?: number; Difference: reliability?: number; | api/@hms.core.map.site.d.ts |
