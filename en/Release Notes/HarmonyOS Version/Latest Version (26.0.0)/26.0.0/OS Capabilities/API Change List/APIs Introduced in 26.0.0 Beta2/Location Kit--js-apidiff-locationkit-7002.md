---
title: "Location Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-locationkit-7002
fileName: js-apidiff-locationkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Location Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：geoLocationManager； API declaration：function on(type: 'locationChange', request: LocationRequest \| ContinuousLocationRequest, callback: Callback<Location>): void; Difference：NA | Class Name：geoLocationManager； API declaration：function on(type: 'locationChange', request: LocationRequest \| ContinuousLocationRequest, callback: Callback<Location>): void; Difference：3301200 | api/@ohos.geoLocationManager.d.ts |
| Error code added | Class Name：geoLocationManager； API declaration：function off(type: 'locationChange', callback?: Callback<Location>): void; Difference：NA | Class Name：geoLocationManager； API declaration：function off(type: 'locationChange', callback?: Callback<Location>): void; Difference：3301100,3301200 | api/@ohos.geoLocationManager.d.ts |
| Error code added | Class Name：geoLocationManager； API declaration：function on(type: 'cachedGnssLocationsChange', request: CachedGnssLocationsRequest, callback: Callback<Array<Location>>): void; Difference：NA | Class Name：geoLocationManager； API declaration：function on(type: 'cachedGnssLocationsChange', request: CachedGnssLocationsRequest, callback: Callback<Array<Location>>): void; Difference：3301200 | api/@ohos.geoLocationManager.d.ts |
| Error code added | Class Name：geoLocationManager； API declaration：function off(type: 'cachedGnssLocationsChange', callback?: Callback<Array<Location>>): void; Difference：NA | Class Name：geoLocationManager； API declaration：function off(type: 'cachedGnssLocationsChange', callback?: Callback<Array<Location>>): void; Difference：3301200 | api/@ohos.geoLocationManager.d.ts |
| Error code deleted | Class Name：geoLocationManager； API declaration：function off(type: 'locationChange', callback?: Callback<Location>): void; Difference：401 | Class Name：geoLocationManager； API declaration：function off(type: 'locationChange', callback?: Callback<Location>): void; Difference：NA | api/@ohos.geoLocationManager.d.ts |
| Permission changed | Class Name：geoLocationManager； API declaration：function off(type: 'locationChange', callback?: Callback<Location>): void; Difference：ohos.permission.APPROXIMATELY_LOCATION | Class Name：geoLocationManager； API declaration：function off(type: 'locationChange', callback?: Callback<Location>): void; Difference：ohos.permission.APPROXIMATELY_LOCATION [since 9 - 24] | api/@ohos.geoLocationManager.d.ts |
| Permission changed | Class Name：geoLocationManager； API declaration：function off(type: 'gnssFenceStatusChange', request: GeofenceRequest, want: WantAgent): void; Difference：ohos.permission.APPROXIMATELY_LOCATION | Class Name：geoLocationManager； API declaration：function off(type: 'gnssFenceStatusChange', request: GeofenceRequest, want: WantAgent): void; Difference：ohos.permission.APPROXIMATELY_LOCATION [since 9 - 24] | api/@ohos.geoLocationManager.d.ts |
| Permission changed | Class Name：geoLocationManager； API declaration：function removeGnssGeofence(geofenceId: number): Promise<void>; Difference：ohos.permission.LOCATION and ohos.permission.APPROXIMATELY_LOCATION | Class Name：geoLocationManager； API declaration：function removeGnssGeofence(geofenceId: number): Promise<void>; Difference：ohos.permission.LOCATION and ohos.permission.APPROXIMATELY_LOCATION [since 12 - 24] | api/@ohos.geoLocationManager.d.ts |
| Permission changed | Class Name：geoLocationManager； API declaration：function removeBeaconFence(beaconFence?: BeaconFence): Promise<void>; Difference：ohos.permission.LOCATION and ohos.permission.APPROXIMATELY_LOCATION | Class Name：geoLocationManager； API declaration：function removeBeaconFence(beaconFence?: BeaconFence): Promise<void>; Difference：ohos.permission.LOCATION and ohos.permission.APPROXIMATELY_LOCATION [since 20 - 24] | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function onLocationChange(request: LocationRequest \| ContinuousLocationRequest, callback: Callback<Location>): void; Difference：function onLocationChange(request: LocationRequest \| ContinuousLocationRequest, callback: Callback<Location>): void; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function offLocationChange(callback?: Callback<Location>): void; Difference：function offLocationChange(callback?: Callback<Location>): void; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function getCurrentDistrict(params?: DistrictRequestParams): Promise<DistrictInfo>; Difference：function getCurrentDistrict(params?: DistrictRequestParams): Promise<DistrictInfo>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function startBluetoothSearch(request: BluetoothSearchRequestParams, callback: Callback<BluetoothScanResult>): void; Difference：function startBluetoothSearch(request: BluetoothSearchRequestParams, callback: Callback<BluetoothScanResult>): void; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function stopBluetoothSearch(callback?: Callback<BluetoothScanResult>): void; Difference：function stopBluetoothSearch(callback?: Callback<BluetoothScanResult>): void; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function getPostProcessingTrack(sportsType: SportsType): Promise<Array<Location>>; Difference：function getPostProcessingTrack(sportsType: SportsType): Promise<Array<Location>>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：export interface BluetoothSearchRequestParams Difference：export interface BluetoothSearchRequestParams | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：BluetoothSearchRequestParams； API declaration：deviceIdArray: Array<string>; Difference：deviceIdArray: Array<string>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：BluetoothSearchRequestParams； API declaration：rssiThreshold?: number; Difference：rssiThreshold?: number; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：interface DistrictInfo Difference：interface DistrictInfo | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictInfo； API declaration：locale?: string; Difference：locale?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictInfo； API declaration：countryCode?: string; Difference：countryCode?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictInfo； API declaration：countryName?: string; Difference：countryName?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictInfo； API declaration：administrativeArea?: string; Difference：administrativeArea?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictInfo； API declaration：subAdministrativeArea?: string; Difference：subAdministrativeArea?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictInfo； API declaration：locality?: string; Difference：locality?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictInfo； API declaration：subLocality?: string; Difference：subLocality?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：export interface DistrictRequestParams Difference：export interface DistrictRequestParams | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictRequestParams； API declaration：locale?: string; Difference：locale?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：DistrictRequestParams； API declaration：timeoutMs?: number; Difference：timeoutMs?: number; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：ContinuousLocationRequest； API declaration：sportsType?: SportsType; Difference：sportsType?: SportsType; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：Location； API declaration：isFromMock?: boolean; Difference：isFromMock?: boolean; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：SportsType； API declaration：SKIING = 4 Difference：SKIING = 4 | api/@ohos.geoLocationManager.d.ts |
