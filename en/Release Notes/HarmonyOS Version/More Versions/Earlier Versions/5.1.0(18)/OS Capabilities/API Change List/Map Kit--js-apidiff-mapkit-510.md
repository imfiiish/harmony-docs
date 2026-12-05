---
title: "Map Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mapkit-510
fileName: js-apidiff-mapkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Map Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: petalMaps; API declaration: function openMapHomePage(context: common.Context): Promise<void>; Difference: NA | Class Name: petalMaps; API declaration: function openMapHomePage(context: common.Context): Promise<void>; Difference: 801 | api/@hms.core.map.petalMaps.d.ts |
| Error code added | Class Name: petalMaps; API declaration: function openMapPoiDetail(context: common.Context, poiDetailParams: PoiDetailParams): Promise<void>; Difference: NA | Class Name: petalMaps; API declaration: function openMapPoiDetail(context: common.Context, poiDetailParams: PoiDetailParams): Promise<void>; Difference: 801 | api/@hms.core.map.petalMaps.d.ts |
| Error code added | Class Name: petalMaps; API declaration: function openMapTextSearch(context: common.Context, textSearchParams: TextSearchParams): Promise<void>; Difference: NA | Class Name: petalMaps; API declaration: function openMapTextSearch(context: common.Context, textSearchParams: TextSearchParams): Promise<void>; Difference: 801 | api/@hms.core.map.petalMaps.d.ts |
| Error code added | Class Name: petalMaps; API declaration: function openMapRoutePlan(context: common.Context, routePlanParams: RoutePlanParams): Promise<void>; Difference: NA | Class Name: petalMaps; API declaration: function openMapRoutePlan(context: common.Context, routePlanParams: RoutePlanParams): Promise<void>; Difference: 801 | api/@hms.core.map.petalMaps.d.ts |
| Error code added | Class Name: petalMaps; API declaration: function openMapNavi(context: common.Context, naviParams: NaviParams): Promise<void>; Difference: NA | Class Name: petalMaps; API declaration: function openMapNavi(context: common.Context, naviParams: NaviParams): Promise<void>; Difference: 801 | api/@hms.core.map.petalMaps.d.ts |
| Error code added | Class Name: sceneMap; API declaration: function queryLocation(context: common.UIAbilityContext, options: LocationQueryOptions): Promise<void>; Difference: NA | Class Name: sceneMap; API declaration: function queryLocation(context: common.UIAbilityContext, options: LocationQueryOptions): Promise<void>; Difference: 801 | api/@hms.core.map.sceneMap.d.ts |
| Error code added | Class Name: sceneMap; API declaration: function chooseLocation(context: common.UIAbilityContext, options: LocationChoosingOptions): Promise<LocationChoosingResult>; Difference: NA | Class Name: sceneMap; API declaration: function chooseLocation(context: common.UIAbilityContext, options: LocationChoosingOptions): Promise<LocationChoosingResult>; Difference: 801 | api/@hms.core.map.sceneMap.d.ts |
| Error code added | Class Name: sceneMap; API declaration: function selectDistrict(context: common.Context, options: DistrictSelectOptions): Promise<DistrictSelectResult>; Difference: NA | Class Name: sceneMap; API declaration: function selectDistrict(context: common.Context, options: DistrictSelectOptions): Promise<DistrictSelectResult>; Difference: 801 | api/@hms.core.map.sceneMap.d.ts |
| Property changed | Class Name: MarkerOptions; API declaration: annotations?: Array<Text>; Difference: Array<Text> | Class Name: MarkerOptions; API declaration: annotations?: Text[]; Difference: Text[] | api/@hms.core.map.mapCommon.d.ts |
