---
title: "Location Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-locationkit-510
fileName: js-apidiff-locationkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Location Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API model switched | Class Name: global; API declaration: export default class FenceExtensionAbility Difference: NA | Class Name: global; API declaration: export default class FenceExtensionAbility Difference: stagemodelonly | api/@ohos.app.ability.FenceExtensionAbility.d.ts |
| API model switched | Class Name: FenceExtensionAbility; API declaration: context: FenceExtensionContext; Difference: NA | Class Name: FenceExtensionAbility; API declaration: context: FenceExtensionContext; Difference: stagemodelonly | api/@ohos.app.ability.FenceExtensionAbility.d.ts |
| API model switched | Class Name: FenceExtensionAbility; API declaration: onFenceStatusChange(transition: geoLocationManager.GeofenceTransition, additions: Record<string, string>): void; Difference: NA | Class Name: FenceExtensionAbility; API declaration: onFenceStatusChange(transition: geoLocationManager.GeofenceTransition, additions: Record<string, string>): void; Difference: stagemodelonly | api/@ohos.app.ability.FenceExtensionAbility.d.ts |
| API model switched | Class Name: FenceExtensionAbility; API declaration: onDestroy(): void; Difference: NA | Class Name: FenceExtensionAbility; API declaration: onDestroy(): void; Difference: stagemodelonly | api/@ohos.app.ability.FenceExtensionAbility.d.ts |
| API model switched | Class Name: global; API declaration: export default class FenceExtensionContext Difference: NA | Class Name: global; API declaration: export default class FenceExtensionContext Difference: stagemodelonly | api/@ohos.app.ability.FenceExtensionContext.d.ts |
| Error code deleted | Class Name: geoLocationManager; API declaration: function on(type: 'locationChange', request: LocationRequest \| ContinuousLocationRequest, callback: Callback<Location>): void; Difference: 3301200 | Class Name: geoLocationManager; API declaration: function on(type: 'locationChange', request: LocationRequest \| ContinuousLocationRequest, callback: Callback<Location>): void; Difference: NA | api/@ohos.geoLocationManager.d.ts |
| Error code deleted | Class Name: geoLocationManager; API declaration: function off(type: 'locationChange', callback?: Callback<Location>): void; Difference: 3301100,3301200 | Class Name: geoLocationManager; API declaration: function off(type: 'locationChange', callback?: Callback<Location>): void; Difference: NA | api/@ohos.geoLocationManager.d.ts |
| Error code deleted | Class Name: geoLocationManager; API declaration: function on(type: 'cachedGnssLocationsChange', request: CachedGnssLocationsRequest, callback: Callback<Array<Location>>): void; Difference: 3301200 | Class Name: geoLocationManager; API declaration: function on(type: 'cachedGnssLocationsChange', request: CachedGnssLocationsRequest, callback: Callback<Array<Location>>): void; Difference: NA | api/@ohos.geoLocationManager.d.ts |
| Error code deleted | Class Name: geoLocationManager; API declaration: function off(type: 'cachedGnssLocationsChange', callback?: Callback<Array<Location>>): void; Difference: 3301200 | Class Name: geoLocationManager; API declaration: function off(type: 'cachedGnssLocationsChange', callback?: Callback<Array<Location>>): void; Difference: NA | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: export enum SportsType Difference: export enum SportsType | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: SportsType; API declaration: RUNNING = 1 Difference: RUNNING = 1 | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: SportsType; API declaration: WALKING Difference: WALKING | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: SportsType; API declaration: CYCLING Difference: CYCLING | api/@ohos.geoLocationManager.d.ts |
