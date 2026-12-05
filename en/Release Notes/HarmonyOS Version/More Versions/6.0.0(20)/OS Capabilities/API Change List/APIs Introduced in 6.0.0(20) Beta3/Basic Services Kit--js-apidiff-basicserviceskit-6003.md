---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-6003
fileName: js-apidiff-basicserviceskit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:11"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API cross-platform permission changed | Class Name: UploadConfig; API declaration: index?: number; Difference: NA | Class Name: UploadConfig; API declaration: index?: number; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: UploadConfig; API declaration: begins?: number; Difference: NA | Class Name: UploadConfig; API declaration: begins?: number; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: UploadConfig; API declaration: ends?: number; Difference: NA | Class Name: UploadConfig; API declaration: ends?: number; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Config; API declaration: proxy?: string; Difference: NA | Class Name: Config; API declaration: proxy?: string; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: agent; API declaration: interface HttpResponse Difference: NA | Class Name: agent; API declaration: interface HttpResponse Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: HttpResponse; API declaration: readonly version: string; Difference: NA | Class Name: HttpResponse; API declaration: readonly version: string; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: HttpResponse; API declaration: readonly statusCode: number; Difference: NA | Class Name: HttpResponse; API declaration: readonly statusCode: number; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: HttpResponse; API declaration: readonly reason: string; Difference: NA | Class Name: HttpResponse; API declaration: readonly reason: string; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: HttpResponse; API declaration: readonly headers: Map<string, Array<string>>; Difference: NA | Class Name: HttpResponse; API declaration: readonly headers: Map<string, Array<string>>; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: on(event: 'pause', callback: (progress: Progress) => void): void; Difference: NA | Class Name: Task; API declaration: on(event: 'pause', callback: (progress: Progress) => void): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: off(event: 'pause', callback?: (progress: Progress) => void): void; Difference: NA | Class Name: Task; API declaration: off(event: 'pause', callback?: (progress: Progress) => void): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: on(event: 'resume', callback: (progress: Progress) => void): void; Difference: NA | Class Name: Task; API declaration: on(event: 'resume', callback: (progress: Progress) => void): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: off(event: 'resume', callback?: (progress: Progress) => void): void; Difference: NA | Class Name: Task; API declaration: off(event: 'resume', callback?: (progress: Progress) => void): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: on(event: 'remove', callback: (progress: Progress) => void): void; Difference: NA | Class Name: Task; API declaration: on(event: 'remove', callback: (progress: Progress) => void): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: off(event: 'remove', callback?: (progress: Progress) => void): void; Difference: NA | Class Name: Task; API declaration: off(event: 'remove', callback?: (progress: Progress) => void): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: on(event: 'response', callback: Callback<HttpResponse>): void; Difference: NA | Class Name: Task; API declaration: on(event: 'response', callback: Callback<HttpResponse>): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: off(event: 'response', callback?: Callback<HttpResponse>): void; Difference: NA | Class Name: Task; API declaration: off(event: 'response', callback?: Callback<HttpResponse>): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: pause(callback: AsyncCallback<void>): void; Difference: NA | Class Name: Task; API declaration: pause(callback: AsyncCallback<void>): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: pause(): Promise<void>; Difference: NA | Class Name: Task; API declaration: pause(): Promise<void>; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: resume(callback: AsyncCallback<void>): void; Difference: NA | Class Name: Task; API declaration: resume(callback: AsyncCallback<void>): void; Difference: crossplatform | api/@ohos.request.d.ts |
| API cross-platform permission changed | Class Name: Task; API declaration: resume(): Promise<void>; Difference: NA | Class Name: Task; API declaration: resume(): Promise<void>; Difference: crossplatform | api/@ohos.request.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace scan Difference: declare namespace scan | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: enum ScanErrorCode Difference: enum ScanErrorCode | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_NO_PERMISSION = 201 Difference: SCAN_ERROR_NO_PERMISSION = 201 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_NOT_SYSTEM_APPLICATION = 202 Difference: SCAN_ERROR_NOT_SYSTEM_APPLICATION = 202 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_INVALID_PARAMETER = 401 Difference: SCAN_ERROR_INVALID_PARAMETER = 401 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_GENERIC_FAILURE = 13100001 Difference: SCAN_ERROR_GENERIC_FAILURE = 13100001 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_RPC_FAILURE = 13100002 Difference: SCAN_ERROR_RPC_FAILURE = 13100002 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_SERVER_FAILURE = 13100003 Difference: SCAN_ERROR_SERVER_FAILURE = 13100003 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_UNSUPPORTED = 13100004 Difference: SCAN_ERROR_UNSUPPORTED = 13100004 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_CANCELED = 13100005 Difference: SCAN_ERROR_CANCELED = 13100005 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_DEVICE_BUSY = 13100006 Difference: SCAN_ERROR_DEVICE_BUSY = 13100006 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_INVALID = 13100007 Difference: SCAN_ERROR_INVALID = 13100007 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_JAMMED = 13100008 Difference: SCAN_ERROR_JAMMED = 13100008 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_NO_DOCS = 13100009 Difference: SCAN_ERROR_NO_DOCS = 13100009 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_COVER_OPEN = 13100010 Difference: SCAN_ERROR_COVER_OPEN = 13100010 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_IO_ERROR = 13100011 Difference: SCAN_ERROR_IO_ERROR = 13100011 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScanErrorCode; API declaration: SCAN_ERROR_NO_MEMORY = 13100012 Difference: SCAN_ERROR_NO_MEMORY = 13100012 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: enum ConstraintType Difference: enum ConstraintType | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ConstraintType; API declaration: SCAN_CONSTRAINT_NONE = 0 Difference: SCAN_CONSTRAINT_NONE = 0 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ConstraintType; API declaration: SCAN_CONSTRAINT_RANGE = 1 Difference: SCAN_CONSTRAINT_RANGE = 1 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ConstraintType; API declaration: SCAN_CONSTRAINT_WORD_LIST = 2 Difference: SCAN_CONSTRAINT_WORD_LIST = 2 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ConstraintType; API declaration: SCAN_CONSTRAINT_STRING_LIST = 3 Difference: SCAN_CONSTRAINT_STRING_LIST = 3 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: enum PhysicalUnit Difference: enum PhysicalUnit | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PhysicalUnit; API declaration: SCAN_UNIT_NONE = 0 Difference: SCAN_UNIT_NONE = 0 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PhysicalUnit; API declaration: SCAN_UNIT_PIXEL = 1 Difference: SCAN_UNIT_PIXEL = 1 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PhysicalUnit; API declaration: SCAN_UNIT_BIT = 2 Difference: SCAN_UNIT_BIT = 2 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PhysicalUnit; API declaration: SCAN_UNIT_MM = 3 Difference: SCAN_UNIT_MM = 3 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PhysicalUnit; API declaration: SCAN_UNIT_DPI = 4 Difference: SCAN_UNIT_DPI = 4 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PhysicalUnit; API declaration: SCAN_UNIT_PERCENT = 5 Difference: SCAN_UNIT_PERCENT = 5 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PhysicalUnit; API declaration: SCAN_UNIT_MICROSECOND = 6 Difference: SCAN_UNIT_MICROSECOND = 6 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: enum OptionValueType Difference: enum OptionValueType | api/@ohos.scan.d.ets |
| API added | NA | Class Name: OptionValueType; API declaration: SCAN_TYPE_BOOL = 0 Difference: SCAN_TYPE_BOOL = 0 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: OptionValueType; API declaration: SCAN_TYPE_INT = 1 Difference: SCAN_TYPE_INT = 1 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: OptionValueType; API declaration: SCAN_TYPE_FIXED = 2 Difference: SCAN_TYPE_FIXED = 2 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: OptionValueType; API declaration: SCAN_TYPE_STRING = 3 Difference: SCAN_TYPE_STRING = 3 | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: enum ScannerSyncMode Difference: enum ScannerSyncMode | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerSyncMode; API declaration: UPDATE_STR = 'update' Difference: UPDATE_STR = 'update' | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerSyncMode; API declaration: DELETE_STR = 'delete' Difference: DELETE_STR = 'delete' | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: enum ScannerDiscoveryMode Difference: enum ScannerDiscoveryMode | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDiscoveryMode; API declaration: TCP_STR = 'TCP' Difference: TCP_STR = 'TCP' | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDiscoveryMode; API declaration: USB_STR = 'USB' Difference: USB_STR = 'USB' | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: interface Range Difference: interface Range | api/@ohos.scan.d.ets |
| API added | NA | Class Name: Range; API declaration: minValue: number; Difference: minValue: number; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: Range; API declaration: maxValue: number; Difference: maxValue: number; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: Range; API declaration: quantValue: number; Difference: quantValue: number; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: interface ScannerParameter Difference: interface ScannerParameter | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionName: string; Difference: optionName: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionIndex: number; Difference: optionIndex: number; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionTitle: string; Difference: optionTitle: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionDesc: string; Difference: optionDesc: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionType: OptionValueType; Difference: optionType: OptionValueType; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionUnit: PhysicalUnit; Difference: optionUnit: PhysicalUnit; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionConstraintType: ConstraintType; Difference: optionConstraintType: ConstraintType; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionConstraintString?: string[]; Difference: optionConstraintString?: string[]; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionConstraintInt?: number[]; Difference: optionConstraintInt?: number[]; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerParameter; API declaration: optionConstraintRange?: Range; Difference: optionConstraintRange?: Range; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: interface ScannerOptionValue Difference: interface ScannerOptionValue | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerOptionValue; API declaration: valueType: OptionValueType; Difference: valueType: OptionValueType; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerOptionValue; API declaration: numValue?: number; Difference: numValue?: number; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerOptionValue; API declaration: strValue?: string; Difference: strValue?: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerOptionValue; API declaration: boolValue?: boolean; Difference: boolValue?: boolean; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: interface PictureScanProgress Difference: interface PictureScanProgress | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PictureScanProgress; API declaration: progress: number; Difference: progress: number; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PictureScanProgress; API declaration: pictureFd: number; Difference: pictureFd: number; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: PictureScanProgress; API declaration: isFinal: boolean; Difference: isFinal: boolean; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: interface ScannerDevice Difference: interface ScannerDevice | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDevice; API declaration: scannerId: string; Difference: scannerId: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDevice; API declaration: discoveryMode: ScannerDiscoveryMode; Difference: discoveryMode: ScannerDiscoveryMode; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDevice; API declaration: uniqueId: string; Difference: uniqueId: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDevice; API declaration: manufacturer: string; Difference: manufacturer: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDevice; API declaration: model: string; Difference: model: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerDevice; API declaration: deviceName: string; Difference: deviceName: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: interface ScannerSyncDevice Difference: interface ScannerSyncDevice | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerSyncDevice; API declaration: scannerId: string; Difference: scannerId: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerSyncDevice; API declaration: discoveryMode: ScannerDiscoveryMode; Difference: discoveryMode: ScannerDiscoveryMode; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerSyncDevice; API declaration: uniqueId: string; Difference: uniqueId: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerSyncDevice; API declaration: syncMode: ScannerSyncMode; Difference: syncMode: ScannerSyncMode; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: ScannerSyncDevice; API declaration: oldScannerId?: string; Difference: oldScannerId?: string; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function init(): Promise<void>; Difference: function init(): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function exit(): Promise<void>; Difference: function exit(): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function startScannerDiscovery(): Promise<void>; Difference: function startScannerDiscovery(): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function openScanner(scannerId: string): Promise<void>; Difference: function openScanner(scannerId: string): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function closeScanner(scannerId: string): Promise<void>; Difference: function closeScanner(scannerId: string): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function getScannerParameter(scannerId: string): Promise<ScannerParameter[]>; Difference: function getScannerParameter(scannerId: string): Promise<ScannerParameter[]>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function setScannerParameter(scannerId: string, optionIndex: number, value: ScannerOptionValue): Promise<void>; Difference: function setScannerParameter(scannerId: string, optionIndex: number, value: ScannerOptionValue): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function setScanAutoOption(scannerId: string, optionIndex: number): Promise<void>; Difference: function setScanAutoOption(scannerId: string, optionIndex: number): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function getScannerCurrentSetting(scannerId: string, optionIndex: number): Promise<ScannerOptionValue>; Difference: function getScannerCurrentSetting(scannerId: string, optionIndex: number): Promise<ScannerOptionValue>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function startScan(scannerId: string, batchMode: boolean): Promise<void>; Difference: function startScan(scannerId: string, batchMode: boolean): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function cancelScan(scannerId: string): Promise<void>; Difference: function cancelScan(scannerId: string): Promise<void>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function getPictureScanProgress(scannerId: string): Promise<PictureScanProgress>; Difference: function getPictureScanProgress(scannerId: string): Promise<PictureScanProgress>; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function on(type: 'scanDeviceFound', callback: Callback<ScannerDevice>): void; Difference: function on(type: 'scanDeviceFound', callback: Callback<ScannerDevice>): void; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function off(type: 'scanDeviceFound', callback?: Callback<ScannerDevice>): void; Difference: function off(type: 'scanDeviceFound', callback?: Callback<ScannerDevice>): void; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function on(type: 'scanDeviceSync', callback: Callback<ScannerSyncDevice>): void; Difference: function on(type: 'scanDeviceSync', callback: Callback<ScannerSyncDevice>): void; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: scan; API declaration: function off(type: 'scanDeviceSync', callback?: Callback<ScannerSyncDevice>): void; Difference: function off(type: 'scanDeviceSync', callback?: Callback<ScannerSyncDevice>): void; | api/@ohos.scan.d.ets |
| API added | NA | Class Name: DevicePowerMode; API declaration: MODE_CUSTOM_POWER_SAVE = 650 Difference: MODE_CUSTOM_POWER_SAVE = 650 | api/@ohos.power.d.ts |
| API added | NA | Class Name: PrintJobSubState; API declaration: PRINT_JOB_BLOCK_DRIVER_EXCEPTION = 17 Difference: PRINT_JOB_BLOCK_DRIVER_EXCEPTION = 17 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobSubState; API declaration: PRINT_JOB_BLOCK_DRIVER_MISSING = 34 Difference: PRINT_JOB_BLOCK_DRIVER_MISSING = 34 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobSubState; API declaration: PRINT_JOB_BLOCK_INTERRUPT = 35 Difference: PRINT_JOB_BLOCK_INTERRUPT = 35 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobSubState; API declaration: PRINT_JOB_BLOCK_PRINTER_UNAVAILABLE = 98 Difference: PRINT_JOB_BLOCK_PRINTER_UNAVAILABLE = 98 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function startDiscoverPrinter(extensionList: Array<string>, callback: AsyncCallback<void>): void; Difference: function startDiscoverPrinter(extensionList: Array<string>, callback: AsyncCallback<void>): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function startDiscoverPrinter(extensionList: Array<string>): Promise<void>; Difference: function startDiscoverPrinter(extensionList: Array<string>): Promise<void>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function stopDiscoverPrinter(callback: AsyncCallback<void>): void; Difference: function stopDiscoverPrinter(callback: AsyncCallback<void>): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function stopDiscoverPrinter(): Promise<void>; Difference: function stopDiscoverPrinter(): Promise<void>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function connectPrinter(printerId: string, callback: AsyncCallback<void>): void; Difference: function connectPrinter(printerId: string, callback: AsyncCallback<void>): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function connectPrinter(printerId: string): Promise<void>; Difference: function connectPrinter(printerId: string): Promise<void>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: interface ResourceInfo Difference: interface ResourceInfo | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: ResourceInfo; API declaration: readonly size: number; Difference: readonly size: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: interface NetworkInfo Difference: interface NetworkInfo | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: NetworkInfo; API declaration: readonly dnsServers: string[]; Difference: readonly dnsServers: string[]; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: interface PerformanceInfo Difference: interface PerformanceInfo | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: PerformanceInfo; API declaration: readonly dnsTime: number; Difference: readonly dnsTime: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: PerformanceInfo; API declaration: readonly connectTime: number; Difference: readonly connectTime: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: PerformanceInfo; API declaration: readonly tlsTime: number; Difference: readonly tlsTime: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: PerformanceInfo; API declaration: readonly firstSendTime: number; Difference: readonly firstSendTime: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: PerformanceInfo; API declaration: readonly firstReceiveTime: number; Difference: readonly firstReceiveTime: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: PerformanceInfo; API declaration: readonly totalTime: number; Difference: readonly totalTime: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: PerformanceInfo; API declaration: readonly redirectTime: number; Difference: readonly redirectTime: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: interface DownloadInfo Difference: interface DownloadInfo | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: DownloadInfo; API declaration: readonly resource: ResourceInfo; Difference: readonly resource: ResourceInfo; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: DownloadInfo; API declaration: readonly network: NetworkInfo; Difference: readonly network: NetworkInfo; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: DownloadInfo; API declaration: readonly performance: PerformanceInfo; Difference: readonly performance: PerformanceInfo; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function getDownloadInfo(url: string): DownloadInfo \| undefined; Difference: function getDownloadInfo(url: string): DownloadInfo \| undefined; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function setDownloadInfoListSize(size: number): void; Difference: function setDownloadInfoListSize(size: number): void; | api/@ohos.request.cacheDownload.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.scan.d.ets Difference: BasicServicesKit | api/@ohos.scan.d.ets |
