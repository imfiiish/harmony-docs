---
title: "Map Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-mapkit-510
fileName: js-apidiff-mapkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:21"
---
# Map Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：petalMaps； API声明：function openMapHomePage(context: common.Context): Promise<void>; 差异内容：NA | 类名：petalMaps； API声明：function openMapHomePage(context: common.Context): Promise<void>; 差异内容：801 | api/@hms.core.map.petalMaps.d.ts |
| 新增错误码 | 类名：petalMaps； API声明：function openMapPoiDetail(context: common.Context, poiDetailParams: PoiDetailParams): Promise<void>; 差异内容：NA | 类名：petalMaps； API声明：function openMapPoiDetail(context: common.Context, poiDetailParams: PoiDetailParams): Promise<void>; 差异内容：801 | api/@hms.core.map.petalMaps.d.ts |
| 新增错误码 | 类名：petalMaps； API声明：function openMapTextSearch(context: common.Context, textSearchParams: TextSearchParams): Promise<void>; 差异内容：NA | 类名：petalMaps； API声明：function openMapTextSearch(context: common.Context, textSearchParams: TextSearchParams): Promise<void>; 差异内容：801 | api/@hms.core.map.petalMaps.d.ts |
| 新增错误码 | 类名：petalMaps； API声明：function openMapRoutePlan(context: common.Context, routePlanParams: RoutePlanParams): Promise<void>; 差异内容：NA | 类名：petalMaps； API声明：function openMapRoutePlan(context: common.Context, routePlanParams: RoutePlanParams): Promise<void>; 差异内容：801 | api/@hms.core.map.petalMaps.d.ts |
| 新增错误码 | 类名：petalMaps； API声明：function openMapNavi(context: common.Context, naviParams: NaviParams): Promise<void>; 差异内容：NA | 类名：petalMaps； API声明：function openMapNavi(context: common.Context, naviParams: NaviParams): Promise<void>; 差异内容：801 | api/@hms.core.map.petalMaps.d.ts |
| 新增错误码 | 类名：sceneMap； API声明：function queryLocation(context: common.UIAbilityContext, options: LocationQueryOptions): Promise<void>; 差异内容：NA | 类名：sceneMap； API声明：function queryLocation(context: common.UIAbilityContext, options: LocationQueryOptions): Promise<void>; 差异内容：801 | api/@hms.core.map.sceneMap.d.ts |
| 新增错误码 | 类名：sceneMap； API声明：function chooseLocation(context: common.UIAbilityContext, options: LocationChoosingOptions): Promise<LocationChoosingResult>; 差异内容：NA | 类名：sceneMap； API声明：function chooseLocation(context: common.UIAbilityContext, options: LocationChoosingOptions): Promise<LocationChoosingResult>; 差异内容：801 | api/@hms.core.map.sceneMap.d.ts |
| 新增错误码 | 类名：sceneMap； API声明：function selectDistrict(context: common.Context, options: DistrictSelectOptions): Promise<DistrictSelectResult>; 差异内容：NA | 类名：sceneMap； API声明：function selectDistrict(context: common.Context, options: DistrictSelectOptions): Promise<DistrictSelectResult>; 差异内容：801 | api/@hms.core.map.sceneMap.d.ts |
| 属性变更 | 类名：MarkerOptions； API声明：annotations?: Array<Text>; 差异内容：Array<Text> | 类名：MarkerOptions； API声明：annotations?: Text[]; 差异内容：Text[] | api/@hms.core.map.mapCommon.d.ts |
