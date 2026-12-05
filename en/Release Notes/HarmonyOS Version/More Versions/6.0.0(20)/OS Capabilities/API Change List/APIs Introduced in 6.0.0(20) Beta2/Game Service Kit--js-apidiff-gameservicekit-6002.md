---
title: "Game Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-gameservicekit-6002
fileName: js-apidiff-gameservicekit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:12"
---
# Game Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface BindParameters Difference: interface BindParameters | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: BindParameters; API declaration: deviceId: string; Difference: deviceId: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: BindParameters; API declaration: networkId: string; Difference: networkId: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface NearbyGameDevice Difference: interface NearbyGameDevice | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyGameDevice; API declaration: deviceName: string; Difference: deviceName: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyGameDevice; API declaration: deviceId: string; Difference: deviceId: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyGameDevice; API declaration: networkId: string; Difference: networkId: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface DiscoveryResult Difference: interface DiscoveryResult | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: DiscoveryResult; API declaration: nearbyGameDevices: Array<NearbyGameDevice>; Difference: nearbyGameDevices: Array<NearbyGameDevice>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: enum Mode Difference: enum Mode | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: Mode; API declaration: API = 1 Difference: API = 1 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: Mode; API declaration: KNOCK = 2 Difference: KNOCK = 2 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: INVALID_PARAMETER = 1018300008 Difference: INVALID_PARAMETER = 1018300008 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function on(type: 'discovery', callback: Callback<DiscoveryResult>): void; Difference: function on(type: 'discovery', callback: Callback<DiscoveryResult>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function off(type: 'discovery', callback?: Callback<DiscoveryResult>): void; Difference: function off(type: 'discovery', callback?: Callback<DiscoveryResult>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function discoveryNearbyGame(): Promise<void>; Difference: function discoveryNearbyGame(): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function bindNearbyGame(bindParameters: BindParameters): Promise<void>; Difference: function bindNearbyGame(bindParameters: BindParameters): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CreateParameters; API declaration: mode?: Mode; Difference: mode?: Mode; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
