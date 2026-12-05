---
title: "Game Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-gameservicekit-510
fileName: js-apidiff-gameservicekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Game Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace gameNearbyTransfer Difference: declare namespace gameNearbyTransfer | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface CreateParameters Difference: interface CreateParameters | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: CreateParameters; API declaration: moduleName: string; Difference: moduleName: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: CreateParameters; API declaration: abilityName: string; Difference: abilityName: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: CreateParameters; API declaration: needShowSystemUI?: boolean; Difference: needShowSystemUI?: boolean; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: CreateParameters; API declaration: context?: common.UIAbilityContext; Difference: context?: common.UIAbilityContext; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface ConnectNotification Difference: interface ConnectNotification | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: ConnectNotification; API declaration: connectState: ConnectState; Difference: connectState: ConnectState; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: ConnectNotification; API declaration: message?: string; Difference: message?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: ConnectNotification; API declaration: remoteDeviceName?: string; Difference: remoteDeviceName?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface CreateResult Difference: interface CreateResult | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: CreateResult; API declaration: localDeviceName: string; Difference: localDeviceName: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: enum ConnectState Difference: enum ConnectState | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: ConnectState; API declaration: CONNECTED = 0 Difference: CONNECTED = 0 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: ConnectState; API declaration: DISCONNECTED = 1 Difference: DISCONNECTED = 1 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface TransferNotification Difference: interface TransferNotification | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferNotification; API declaration: transferState: TransferState; Difference: transferState: TransferState; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferNotification; API declaration: transferInfo: TransferInfo; Difference: transferInfo: TransferInfo; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferNotification; API declaration: fileStoragePath?: string; Difference: fileStoragePath?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: enum TransferState Difference: enum TransferState | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: SEND_START = 0 Difference: SEND_START = 0 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: SEND_PROCESS = 1 Difference: SEND_PROCESS = 1 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: SEND_FINISH = 2 Difference: SEND_FINISH = 2 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: SEND_ERROR = 3 Difference: SEND_ERROR = 3 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: RECEIVE_START = 4 Difference: RECEIVE_START = 4 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: RECEIVE_PROCESS = 5 Difference: RECEIVE_PROCESS = 5 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: RECEIVE_FINISH = 6 Difference: RECEIVE_FINISH = 6 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferState; API declaration: RECEIVE_ERROR = 7 Difference: RECEIVE_ERROR = 7 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface FileInfo Difference: interface FileInfo | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: FileInfo; API declaration: path: string; Difference: path: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: FileInfo; API declaration: hash?: string; Difference: hash?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface PackageInfo Difference: interface PackageInfo | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfo; API declaration: name?: string; Difference: name?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfo; API declaration: version?: string; Difference: version?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfo; API declaration: files?: Array<FileInfo>; Difference: files?: Array<FileInfo>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfo; API declaration: extraData?: string; Difference: extraData?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface PackageFile Difference: interface PackageFile | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageFile; API declaration: srcPath: string; Difference: srcPath: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageFile; API declaration: destPath: string; Difference: destPath: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface PackageData Difference: interface PackageData | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageData; API declaration: name?: string; Difference: name?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageData; API declaration: version?: string; Difference: version?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageData; API declaration: files: Array<PackageFile>; Difference: files: Array<PackageFile>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface ReturnResult Difference: interface ReturnResult | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: ReturnResult; API declaration: code: number; Difference: code: number; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: ReturnResult; API declaration: message?: string; Difference: message?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: enum PackageInfoResultCode Difference: enum PackageInfoResultCode | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfoResultCode; API declaration: ERROR = -1 Difference: ERROR = -1 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfoResultCode; API declaration: PACKAGE_AVAILABLE_COMPARED = 0 Difference: PACKAGE_AVAILABLE_COMPARED = 0 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfoResultCode; API declaration: PACKAGE_UNAVAILABLE_COMPARED = 1 Difference: PACKAGE_UNAVAILABLE_COMPARED = 1 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface PackageInfoResult Difference: interface PackageInfoResult | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfoResult; API declaration: packageInfoResultCode: PackageInfoResultCode; Difference: packageInfoResultCode: PackageInfoResultCode; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: PackageInfoResult; API declaration: message?: string; Difference: message?: string; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: interface TransferInfo Difference: interface TransferInfo | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferInfo; API declaration: expectedTime: number; Difference: expectedTime: number; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferInfo; API declaration: transferredPackageSize: number; Difference: transferredPackageSize: number; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferInfo; API declaration: totalPackageSize: number; Difference: totalPackageSize: number; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: TransferInfo; API declaration: rate: number; Difference: rate: number; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: enum NearbyTransferErrorCode Difference: enum NearbyTransferErrorCode | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: INTERNAL_ERROR = 1018300001 Difference: INTERNAL_ERROR = 1018300001 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: AUTH_FAILED = 1018300002 Difference: AUTH_FAILED = 1018300002 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: INVALID_REQUEST = 1018300003 Difference: INVALID_REQUEST = 1018300003 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: NO_SERVICE_AVAILABLE = 1018300004 Difference: NO_SERVICE_AVAILABLE = 1018300004 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: WLAN_BLUETOOTH_MUST_BE_ON = 1018300005 Difference: WLAN_BLUETOOTH_MUST_BE_ON = 1018300005 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: PUBLISH_FAILED = 1018300006 Difference: PUBLISH_FAILED = 1018300006 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: NearbyTransferErrorCode; API declaration: DISCOVERY_FAILED = 1018300007 Difference: DISCOVERY_FAILED = 1018300007 | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function on(type: 'connectNotify', callback: Callback<ConnectNotification>): void; Difference: function on(type: 'connectNotify', callback: Callback<ConnectNotification>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function off(type: 'connectNotify', callback?: Callback<ConnectNotification>): void; Difference: function off(type: 'connectNotify', callback?: Callback<ConnectNotification>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function on(type: 'receivePackageInfo', callback: Callback<PackageInfo>): void; Difference: function on(type: 'receivePackageInfo', callback: Callback<PackageInfo>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function off(type: 'receivePackageInfo', callback?: Callback<PackageInfo>): void; Difference: function off(type: 'receivePackageInfo', callback?: Callback<PackageInfo>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function on(type: 'transferNotify', callback: Callback<TransferNotification>): void; Difference: function on(type: 'transferNotify', callback: Callback<TransferNotification>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function off(type: 'transferNotify', callback?: Callback<TransferNotification>): void; Difference: function off(type: 'transferNotify', callback?: Callback<TransferNotification>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function on(type: 'error', callback: Callback<ReturnResult>): void; Difference: function on(type: 'error', callback: Callback<ReturnResult>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function off(type: 'error', callback?: Callback<ReturnResult>): void; Difference: function off(type: 'error', callback?: Callback<ReturnResult>): void; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function create(createParameters: CreateParameters): Promise<CreateResult>; Difference: function create(createParameters: CreateParameters): Promise<CreateResult>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function publishNearbyGame(): Promise<void>; Difference: function publishNearbyGame(): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function autoBindNearbyGame(): Promise<void>; Difference: function autoBindNearbyGame(): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function acceptCollaboration(acceptParameters: Record<string, object>): Promise<void>; Difference: function acceptCollaboration(acceptParameters: Record<string, object>): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function sendPackageInfo(packageInfo: PackageInfo): Promise<void>; Difference: function sendPackageInfo(packageInfo: PackageInfo): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function replyPackageInfoResult(packageInfoResult: PackageInfoResult): Promise<void>; Difference: function replyPackageInfoResult(packageInfoResult: PackageInfoResult): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function transferPackageData(packageData: PackageData): Promise<void>; Difference: function transferPackageData(packageData: PackageData): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gameNearbyTransfer; API declaration: function destroy(): Promise<void>; Difference: function destroy(): Promise<void>; | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
| API added | NA | Class Name: gamePerformance; API declaration: enum GameCustomTag Difference: enum GameCustomTag | api/@hms.core.gameservice.gameperformance.d.ts |
| API added | NA | Class Name: GameCustomTag; API declaration: CRASH = 1 Difference: CRASH = 1 | api/@hms.core.gameservice.gameperformance.d.ts |
| API added | NA | Class Name: gamePerformance; API declaration: function addGameCustomData(data: Record<string, string>, tag: GameCustomTag): void; Difference: function addGameCustomData(data: Record<string, string>, tag: GameCustomTag): void; | api/@hms.core.gameservice.gameperformance.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.gameservice.gamenearbytransfer.d.ts Difference: GameServiceKit | api/@hms.core.gameservice.gamenearbytransfer.d.ts |
