---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-6101
fileName: js-apidiff-basicserviceskit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:11"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: GZip; API declaration: gzputc(char: number): Promise<number>; Difference: char: number | Class Name: GZip; API declaration: gzputc(ch: number): Promise<number>; Difference: ch: number | api/@ohos.zlib.d.ts |
| Enumerated value assignment changed | Class Name: BatteryCapacityLevel; API declaration: LEVEL_FULL Difference: 0 | Class Name: BatteryCapacityLevel; API declaration: LEVEL_FULL Difference: 1 | api/@ohos.batteryInfo.d.ts |
| Enumerated value assignment changed | Class Name: BatteryCapacityLevel; API declaration: LEVEL_HIGH Difference: 1 | Class Name: BatteryCapacityLevel; API declaration: LEVEL_HIGH Difference: 2 | api/@ohos.batteryInfo.d.ts |
| Enumerated value assignment changed | Class Name: BatteryCapacityLevel; API declaration: LEVEL_NORMAL Difference: 2 | Class Name: BatteryCapacityLevel; API declaration: LEVEL_NORMAL Difference: 3 | api/@ohos.batteryInfo.d.ts |
| Enumerated value assignment changed | Class Name: BatteryCapacityLevel; API declaration: LEVEL_LOW Difference: 3 | Class Name: BatteryCapacityLevel; API declaration: LEVEL_LOW Difference: 4 | api/@ohos.batteryInfo.d.ts |
| Enumerated value assignment changed | Class Name: BatteryCapacityLevel; API declaration: LEVEL_WARNING Difference: 4 | Class Name: BatteryCapacityLevel; API declaration: LEVEL_WARNING Difference: 5 | api/@ohos.batteryInfo.d.ts |
| Enumerated value assignment changed | Class Name: BatteryCapacityLevel; API declaration: LEVEL_CRITICAL Difference: 5 | Class Name: BatteryCapacityLevel; API declaration: LEVEL_CRITICAL Difference: 6 | api/@ohos.batteryInfo.d.ts |
| Enumerated value assignment changed | Class Name: BatteryCapacityLevel; API declaration: LEVEL_SHUTDOWN Difference: 6 | Class Name: BatteryCapacityLevel; API declaration: LEVEL_SHUTDOWN Difference: 7 | api/@ohos.batteryInfo.d.ts |
| API added | NA | Class Name: BatteryCapacityLevel; API declaration: LEVEL_NONE Difference: LEVEL_NONE | api/@ohos.batteryInfo.d.ts |
| API added | NA | Class Name: ReturnStatus; API declaration: ERRNO = -1 Difference: ERRNO = -1 | api/@ohos.zlib.d.ts |
| API added | NA | Class Name: ReturnStatus; API declaration: STREAM_ERROR = -2 Difference: STREAM_ERROR = -2 | api/@ohos.zlib.d.ts |
| API added | NA | Class Name: ReturnStatus; API declaration: DATA_ERROR = -3 Difference: DATA_ERROR = -3 | api/@ohos.zlib.d.ts |
| API added | NA | Class Name: ReturnStatus; API declaration: MEM_ERROR = -4 Difference: MEM_ERROR = -4 | api/@ohos.zlib.d.ts |
| API added | NA | Class Name: ReturnStatus; API declaration: BUF_ERROR = -5 Difference: BUF_ERROR = -5 | api/@ohos.zlib.d.ts |
| API added | NA | Class Name: global; API declaration: export const enum SuppressWarningsType Difference: export const enum SuppressWarningsType | api/@ohos.annotation.d.ets |
| API added | NA | Class Name: SuppressWarningsType; API declaration: COMPATIBILITY = 'compatibility' Difference: COMPATIBILITY = 'compatibility' | api/@ohos.annotation.d.ets |
| API added | NA | Class Name: Support; API declaration: COMMON_EVENT_BLUETOOTH_HOST_SCAN_MODE_CHANGE = 'usual.event.bluetooth.host.SCAN_MODE_CHANGE' Difference: COMMON_EVENT_BLUETOOTH_HOST_SCAN_MODE_CHANGE = 'usual.event.bluetooth.host.SCAN_MODE_CHANGE' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: Support; API declaration: COMMON_EVENT_TABLET_MODE_CHANGED = 'usual.event.TABLET_MODE_CHANGED' Difference: COMMON_EVENT_TABLET_MODE_CHANGED = 'usual.event.TABLET_MODE_CHANGED' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: Support; API declaration: COMMON_EVENT_LID_STATE_CHANGED = 'usual.event.LID_STATE_CHANGED' Difference: COMMON_EVENT_LID_STATE_CHANGED = 'usual.event.LID_STATE_CHANGED' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrintJobData Difference: interface PrintJobData | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: printerId: string; Difference: printerId: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: jobName: string; Difference: jobName: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: documentFormat: PrintDocumentFormat; Difference: documentFormat: PrintDocumentFormat; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: docFlavor: DocFlavor; Difference: docFlavor: DocFlavor; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: copyNumber: number; Difference: copyNumber: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: isLandscape: boolean; Difference: isLandscape: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: colorMode: PrintColorMode; Difference: colorMode: PrintColorMode; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: duplexMode: PrintDuplexMode; Difference: duplexMode: PrintDuplexMode; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: pageSize: PrintPageSize; Difference: pageSize: PrintPageSize; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: jobId?: string; Difference: jobId?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: fdList?: number[]; Difference: fdList?: number[]; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: binaryData?: Uint8Array; Difference: binaryData?: Uint8Array; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: printQuality?: PrintQuality; Difference: printQuality?: PrintQuality; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: mediaType?: string; Difference: mediaType?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: isBorderless?: boolean; Difference: isBorderless?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: isAutoRotate?: boolean; Difference: isAutoRotate?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: isReverse?: boolean; Difference: isReverse?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: isCollate?: boolean; Difference: isCollate?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: isSequential?: boolean; Difference: isSequential?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJobData; API declaration: options?: string; Difference: options?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: enum PrintDocumentFormat Difference: enum PrintDocumentFormat | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintDocumentFormat; API declaration: DOCUMENT_FORMAT_AUTO = 0 Difference: DOCUMENT_FORMAT_AUTO = 0 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintDocumentFormat; API declaration: DOCUMENT_FORMAT_JPEG = 1 Difference: DOCUMENT_FORMAT_JPEG = 1 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintDocumentFormat; API declaration: DOCUMENT_FORMAT_PDF = 2 Difference: DOCUMENT_FORMAT_PDF = 2 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintDocumentFormat; API declaration: DOCUMENT_FORMAT_POSTSCRIPT = 3 Difference: DOCUMENT_FORMAT_POSTSCRIPT = 3 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintDocumentFormat; API declaration: DOCUMENT_FORMAT_TEXT = 4 Difference: DOCUMENT_FORMAT_TEXT = 4 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintDocumentFormat; API declaration: DOCUMENT_FORMAT_RAW = 5 Difference: DOCUMENT_FORMAT_RAW = 5 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: enum DocFlavor Difference: enum DocFlavor | api/@ohos.print.d.ts |
| API added | NA | Class Name: DocFlavor; API declaration: FILE_DESCRIPTOR = 0 Difference: FILE_DESCRIPTOR = 0 | api/@ohos.print.d.ts |
| API added | NA | Class Name: DocFlavor; API declaration: BYTES = 1 Difference: BYTES = 1 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function startPrint(job: PrintJobData): Promise<void>; Difference: function startPrint(job: PrintJobData): Promise<void>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: enum CacheStrategy Difference: enum CacheStrategy | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: CacheStrategy; API declaration: FORCE = 0 Difference: FORCE = 0 | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: CacheStrategy; API declaration: LAZY = 1 Difference: LAZY = 1 | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: enum ErrorCode Difference: enum ErrorCode | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: ErrorCode; API declaration: OTHERS = 0xFF Difference: OTHERS = 0xFF | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: ErrorCode; API declaration: DNS = 0x00 Difference: DNS = 0x00 | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: ErrorCode; API declaration: TCP = 0x10 Difference: TCP = 0x10 | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: ErrorCode; API declaration: SSL = 0x20 Difference: SSL = 0x20 | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: ErrorCode; API declaration: HTTP = 0x30 Difference: HTTP = 0x30 | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: CacheDownloadOptions; API declaration: cacheStrategy?: CacheStrategy; Difference: cacheStrategy?: CacheStrategy; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: NetworkInfo; API declaration: readonly ip?: string; Difference: readonly ip?: string; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: interface DownloadError Difference: interface DownloadError | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: DownloadError; API declaration: readonly errorCode: ErrorCode; Difference: readonly errorCode: ErrorCode; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: DownloadError; API declaration: readonly message: string; Difference: readonly message: string; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function clearMemoryCache(): void; Difference: function clearMemoryCache(): void; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function clearFileCache(): void; Difference: function clearFileCache(): void; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function onDownloadSuccess(url: string, callback: Callback<void>): void; Difference: function onDownloadSuccess(url: string, callback: Callback<void>): void; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function onDownloadError(url: string, callback: Callback<DownloadError>): void; Difference: function onDownloadError(url: string, callback: Callback<DownloadError>): void; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function offDownloadSuccess(url: string, callback?: Callback<void>): void; Difference: function offDownloadSuccess(url: string, callback?: Callback<void>): void; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: function offDownloadError(url: string, callback?: Callback<DownloadError>): void; Difference: function offDownloadError(url: string, callback?: Callback<DownloadError>): void; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: RunningLockType; API declaration: BACKGROUND_USER_IDLE = 129 Difference: BACKGROUND_USER_IDLE = 129 | api/@ohos.runningLock.d.ts |
| API added | NA | Class Name: settings; API declaration: function openInputMethodSettings(context: Context): void; Difference: function openInputMethodSettings(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name: settings; API declaration: function openInputMethodDetail(context: Context, bundleName: string, inputMethodId: string): void; Difference: function openInputMethodDetail(context: Context, bundleName: string, inputMethodId: string): void; | api/@ohos.settings.d.ts |
| Incompatible refactoring of property types with anonymous objects | Class Name: PasteDataProperty; API declaration: additions: { [key: string]: object; }; Difference: { [key: string]: object; } | Class Name: PasteDataProperty; API declaration: additions: Record<string, object>; Difference: Record<string, object> | api/@ohos.pasteboard.d.ts |
| Incompatible refactoring of property types with anonymous objects | Class Name: PasteDataRecord; API declaration: data: { [mimeType: string]: ArrayBuffer; }; Difference: { [mimeType: string]: ArrayBuffer; } | Class Name: PasteDataRecord; API declaration: data: Record<string, ArrayBuffer>; Difference: Record<string, ArrayBuffer> | api/@ohos.pasteboard.d.ts |
