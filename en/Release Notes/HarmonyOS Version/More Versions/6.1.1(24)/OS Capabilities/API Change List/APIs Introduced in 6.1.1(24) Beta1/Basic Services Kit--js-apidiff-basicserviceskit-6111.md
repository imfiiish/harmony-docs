---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-6111
fileName: js-apidiff-basicserviceskit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:11"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare class SelectionExtensionAbility Difference: declare class SelectionExtensionAbility | api/@ohos.selectionInput.SelectionExtensionAbility.d.ts |
| API added | NA | Class Name: SelectionExtensionAbility; API declaration: context: SelectionExtensionContext; Difference: context: SelectionExtensionContext; | api/@ohos.selectionInput.SelectionExtensionAbility.d.ts |
| API added | NA | Class Name: SelectionExtensionAbility; API declaration: onConnect(want: Want): rpc.RemoteObject; Difference: onConnect(want: Want): rpc.RemoteObject; | api/@ohos.selectionInput.SelectionExtensionAbility.d.ts |
| API added | NA | Class Name: SelectionExtensionAbility; API declaration: onDisconnect(): void; Difference: onDisconnect(): void; | api/@ohos.selectionInput.SelectionExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: declare class SelectionExtensionContext Difference: declare class SelectionExtensionContext | api/@ohos.selectionInput.SelectionExtensionContext.d.ts |
| API added | NA | Class Name: SelectionExtensionContext; API declaration: startAbility(want: Want): Promise<void>; Difference: startAbility(want: Want): Promise<void>; | api/@ohos.selectionInput.SelectionExtensionContext.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace selectionManager Difference: declare namespace selectionManager | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: function on(type: 'selectionCompleted', callback: Callback<SelectionInfo>): void; Difference: function on(type: 'selectionCompleted', callback: Callback<SelectionInfo>): void; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: function off(type: 'selectionCompleted', callback?: Callback<SelectionInfo>): void; Difference: function off(type: 'selectionCompleted', callback?: Callback<SelectionInfo>): void; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: function getSelectionContent(): Promise<string>; Difference: function getSelectionContent(): Promise<string>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: function createPanel(ctx: Context, info: PanelInfo): Promise<Panel>; Difference: function createPanel(ctx: Context, info: PanelInfo): Promise<Panel>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: function destroyPanel(panel: Panel): Promise<void>; Difference: function destroyPanel(panel: Panel): Promise<void>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: interface SelectionInfo Difference: interface SelectionInfo | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: selectionType: SelectionType; Difference: selectionType: SelectionType; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: startDisplayX: number; Difference: startDisplayX: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: startDisplayY: number; Difference: startDisplayY: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: endDisplayX: number; Difference: endDisplayX: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: endDisplayY: number; Difference: endDisplayY: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: startWindowX: number; Difference: startWindowX: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: startWindowY: number; Difference: startWindowY: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: endWindowX: number; Difference: endWindowX: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: endWindowY: number; Difference: endWindowY: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: displayID: number; Difference: displayID: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: windowID: number; Difference: windowID: number; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionInfo; API declaration: bundleName: string; Difference: bundleName: string; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: interface Panel Difference: interface Panel | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: setUiContent(path: string): Promise<void>; Difference: setUiContent(path: string): Promise<void>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: show(): Promise<void>; Difference: show(): Promise<void>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: hide(): Promise<void>; Difference: hide(): Promise<void>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: startMoving(): Promise<void>; Difference: startMoving(): Promise<void>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: moveToGlobalDisplay(x: number, y: number): Promise<void>; Difference: moveToGlobalDisplay(x: number, y: number): Promise<void>; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: on(type: 'destroyed', callback: Callback<void>): void; Difference: on(type: 'destroyed', callback: Callback<void>): void; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: off(type: 'destroyed', callback?: Callback<void>): void; Difference: off(type: 'destroyed', callback?: Callback<void>): void; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: on(type: 'hidden', callback: Callback<void>): void; Difference: on(type: 'hidden', callback: Callback<void>): void; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: Panel; API declaration: off(type: 'hidden', callback?: Callback<void>): void; Difference: off(type: 'hidden', callback?: Callback<void>): void; | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: selectionManager; API declaration: enum SelectionType Difference: enum SelectionType | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionType; API declaration: MOUSE_MOVE = 1 Difference: MOUSE_MOVE = 1 | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionType; API declaration: DOUBLE_CLICK = 2 Difference: DOUBLE_CLICK = 2 | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: SelectionType; API declaration: TRIPLE_CLICK = 3 Difference: TRIPLE_CLICK = 3 | api/@ohos.selectionInput.selectionManager.d.ts |
| API added | NA | Class Name: global; API declaration: export interface PanelInfo Difference: export interface PanelInfo | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: PanelInfo; API declaration: panelType: PanelType; Difference: panelType: PanelType; | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: PanelInfo; API declaration: x: number; Difference: x: number; | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: PanelInfo; API declaration: y: number; Difference: y: number; | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: PanelInfo; API declaration: width: number; Difference: width: number; | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: PanelInfo; API declaration: height: number; Difference: height: number; | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: global; API declaration: export enum PanelType Difference: export enum PanelType | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: PanelType; API declaration: MENU_PANEL = 1 Difference: MENU_PANEL = 1 | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: PanelType; API declaration: MAIN_PANEL = 2 Difference: MAIN_PANEL = 2 | api/@ohos.selectionInput.SelectionPanel.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace settingsLite Difference: declare namespace settingsLite | api/@ohos.settingsLite.d.ts |
| API added | NA | Class Name: settingsLite; API declaration: function openPinSettingPage(): void; Difference: function openPinSettingPage(): void; | api/@ohos.settingsLite.d.ts |
| API added | NA | Class Name: settingsLite; API declaration: function openNfcSettingsPage(): void; Difference: function openNfcSettingsPage(): void; | api/@ohos.settingsLite.d.ts |
| API added | NA | Class Name: settingsLite; API declaration: function openDoubleClickSettingsPage(): void; Difference: function openDoubleClickSettingsPage(): void; | api/@ohos.settingsLite.d.ts |
| API added | NA | Class Name: settingsLite; API declaration: interface ClickCallback Difference: interface ClickCallback | api/@ohos.settingsLite.d.ts |
| API added | NA | Class Name: ClickCallback; API declaration: onResult(result: boolean): void; Difference: onResult(result: boolean): void; | api/@ohos.settingsLite.d.ts |
| API added | NA | Class Name: settingsLite; API declaration: function isDoubleClickAppForSelf(callback: ClickCallback): void; Difference: function isDoubleClickAppForSelf(callback: ClickCallback): void; | api/@ohos.settingsLite.d.ts |
| API added | NA | Class Name: Pattern; API declaration: HTTP_URL = 3 Difference: HTTP_URL = 3 | api/@ohos.pasteboard.d.ts |
| API added | NA | Class Name: Pattern; API declaration: FLIGHT_NUMBER = 4 Difference: FLIGHT_NUMBER = 4 | api/@ohos.pasteboard.d.ts |
| API added | NA | Class Name: SystemPasteboard; API declaration: hasRemoteData(): boolean; Difference: hasRemoteData(): boolean; | api/@ohos.pasteboard.d.ts |
| API added | NA | Class Name: PrintExtensionAbility; API declaration: public onStartPrintJob(jobInfo: print.PrintJob): void; Difference: public onStartPrintJob(jobInfo: print.PrintJob): void; | api/@ohos.app.ability.PrintExtensionAbility.d.ts |
| API added | NA | Class Name: PrintExtensionAbility; API declaration: public onCancelPrintJob(jobInfo: print.PrintJob): void; Difference: public onCancelPrintJob(jobInfo: print.PrintJob): void; | api/@ohos.app.ability.PrintExtensionAbility.d.ts |
| API added | NA | Class Name: PrintExtensionAbility; API declaration: public onRequestPrinterCapability(printerId: number): print.PrinterCapability; Difference: public onRequestPrinterCapability(printerId: number): print.PrinterCapability; | api/@ohos.app.ability.PrintExtensionAbility.d.ts |
| API added | NA | Class Name: Support; API declaration: COMMON_EVENT_BLUETOOTH_A2DPSOURCE_PLAY_STATE_CHANGE = 'usual.event.bluetooth.a2dpsource.PLAY_STATE_CHANGE' Difference: COMMON_EVENT_BLUETOOTH_A2DPSOURCE_PLAY_STATE_CHANGE = 'usual.event.bluetooth.a2dpsource.PLAY_STATE_CHANGE' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: Support; API declaration: COMMON_EVENT_BLUETOOTH_SCO_CONNECT_STATE_CHANGE = 'usual.event.bluetooth.SCO_CONNECT_STATE_CHANGE' Difference: COMMON_EVENT_BLUETOOTH_SCO_CONNECT_STATE_CHANGE = 'usual.event.bluetooth.SCO_CONNECT_STATE_CHANGE' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrintMargin Difference: interface PrintMargin | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintMargin; API declaration: top?: number; Difference: top?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintMargin; API declaration: bottom?: number; Difference: bottom?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintMargin; API declaration: left?: number; Difference: left?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintMargin; API declaration: right?: number; Difference: right?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrinterRange Difference: interface PrinterRange | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterRange; API declaration: startPage?: number; Difference: startPage?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterRange; API declaration: endPage?: number; Difference: endPage?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterRange; API declaration: pages?: Array<number>; Difference: pages?: Array<number>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PreviewAttribute Difference: interface PreviewAttribute | api/@ohos.print.d.ts |
| API added | NA | Class Name: PreviewAttribute; API declaration: previewRange: PrinterRange; Difference: previewRange: PrinterRange; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PreviewAttribute; API declaration: result?: number; Difference: result?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrintResolution Difference: interface PrintResolution | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintResolution; API declaration: id: string; Difference: id: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintResolution; API declaration: horizontalDpi: number; Difference: horizontalDpi: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintResolution; API declaration: verticalDpi: number; Difference: verticalDpi: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrinterCapability Difference: interface PrinterCapability | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterCapability; API declaration: colorMode: number; Difference: colorMode: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterCapability; API declaration: duplexMode: number; Difference: duplexMode: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterCapability; API declaration: pageSize: Array<PrintPageSize>; Difference: pageSize: Array<PrintPageSize>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterCapability; API declaration: resolution?: Array<PrintResolution>; Difference: resolution?: Array<PrintResolution>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterCapability; API declaration: minMargin?: PrintMargin; Difference: minMargin?: PrintMargin; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterCapability; API declaration: options?: Object; Difference: options?: Object; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrinterInfo Difference: interface PrinterInfo | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInfo; API declaration: printerId: string; Difference: printerId: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInfo; API declaration: printerName: string; Difference: printerName: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInfo; API declaration: printerState: PrinterState; Difference: printerState: PrinterState; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInfo; API declaration: printerIcon?: number; Difference: printerIcon?: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInfo; API declaration: description?: string; Difference: description?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInfo; API declaration: capability?: PrinterCapability; Difference: capability?: PrinterCapability; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInfo; API declaration: options?: Object; Difference: options?: Object; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrintJob Difference: interface PrintJob | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: fdList: Array<number>; Difference: fdList: Array<number>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: jobId: string; Difference: jobId: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: printerId: string; Difference: printerId: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: jobState: PrintJobState; Difference: jobState: PrintJobState; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: jobSubstate: PrintJobSubState; Difference: jobSubstate: PrintJobSubState; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: copyNumber: number; Difference: copyNumber: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: pageRange: PrinterRange; Difference: pageRange: PrinterRange; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: isSequential: boolean; Difference: isSequential: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: pageSize: PrintPageSize; Difference: pageSize: PrintPageSize; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: isLandscape: boolean; Difference: isLandscape: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: colorMode: number; Difference: colorMode: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: duplexMode: number; Difference: duplexMode: number; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: margin?: PrintMargin; Difference: margin?: PrintMargin; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: preview?: PreviewAttribute; Difference: preview?: PreviewAttribute; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintJob; API declaration: options?: Object; Difference: options?: Object; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintErrorCode; API declaration: E_PRINT_SMB_LOGIN_LOCKOUT = 13100012 Difference: E_PRINT_SMB_LOGIN_LOCKOUT = 13100012 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintErrorCode; API declaration: E_PRINT_SMB_CONNECTION_FAILURE = 13100013 Difference: E_PRINT_SMB_CONNECTION_FAILURE = 13100013 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintErrorCode; API declaration: E_PRINT_SMB_INVALID_CREDENTIALS = 13100014 Difference: E_PRINT_SMB_INVALID_CREDENTIALS = 13100014 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function updatePrintJobState(jobId: string, state: PrintJobState, subState: PrintJobSubState, callback: AsyncCallback<void>): void; Difference: function updatePrintJobState(jobId: string, state: PrintJobState, subState: PrintJobSubState, callback: AsyncCallback<void>): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function updatePrintJobState(jobId: string, state: PrintJobState, subState: PrintJobSubState): Promise<void>; Difference: function updatePrintJobState(jobId: string, state: PrintJobState, subState: PrintJobSubState): Promise<void>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInformation; API declaration: selectedDriver?: PpdInfo; Difference: selectedDriver?: PpdInfo; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterInformation; API declaration: selectedProtocol?: string; Difference: selectedProtocol?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultColorMode?: PrintColorMode; Difference: defaultColorMode?: PrintColorMode; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultCollate?: boolean; Difference: defaultCollate?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultReverse?: boolean; Difference: defaultReverse?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function updatePrinterInformation(printerInformation: PrinterInformation): Promise<void>; Difference: function updatePrinterInformation(printerInformation: PrinterInformation): Promise<void>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface SharedHost Difference: interface SharedHost | api/@ohos.print.d.ts |
| API added | NA | Class Name: SharedHost; API declaration: ip: string; Difference: ip: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: SharedHost; API declaration: shareName: string; Difference: shareName: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: SharedHost; API declaration: workgroupName: string; Difference: workgroupName: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PpdInfo Difference: interface PpdInfo | api/@ohos.print.d.ts |
| API added | NA | Class Name: PpdInfo; API declaration: manufacturer: string; Difference: manufacturer: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PpdInfo; API declaration: nickName: string; Difference: nickName: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PpdInfo; API declaration: ppdName: string; Difference: ppdName: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function addPrinter(printerName: string, uri: string, ppdName?: string, options?: string): Promise<boolean>; Difference: function addPrinter(printerName: string, uri: string, ppdName?: string, options?: string): Promise<boolean>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: enum WatermarkHandleResult Difference: enum WatermarkHandleResult | api/@ohos.print.d.ts |
| API added | NA | Class Name: WatermarkHandleResult; API declaration: WATERMARK_HANDLE_SUCCESS = 0 Difference: WATERMARK_HANDLE_SUCCESS = 0 | api/@ohos.print.d.ts |
| API added | NA | Class Name: WatermarkHandleResult; API declaration: WATERMARK_HANDLE_FAILURE = 1 Difference: WATERMARK_HANDLE_FAILURE = 1 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: type WatermarkCallback = (jobId: string, fd: number) => void; Difference: type WatermarkCallback = (jobId: string, fd: number) => void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function registerWatermarkCallback(callback: WatermarkCallback): void; Difference: function registerWatermarkCallback(callback: WatermarkCallback): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function unregisterWatermarkCallback(callback?: WatermarkCallback): void; Difference: function unregisterWatermarkCallback(callback?: WatermarkCallback): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function notifyWatermarkComplete(jobId: string, result: WatermarkHandleResult): void; Difference: function notifyWatermarkComplete(jobId: string, result: WatermarkHandleResult): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: settings; API declaration: function openBiometricsSettingsPage(context: Context): void; Difference: function openBiometricsSettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name: settings; API declaration: function openNfcSettingsPage(context: Context): void; Difference: function openNfcSettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name: settings; API declaration: function openDoubleClickSettingsPage(context: Context): void; Difference: function openDoubleClickSettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name: settings; API declaration: function isDoubleClickAppForSelf(): Promise<boolean>; Difference: function isDoubleClickAppForSelf(): Promise<boolean>; | api/@ohos.settings.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.selectionInput.SelectionExtensionAbility.d.ts Difference: BasicServicesKit | api/@ohos.selectionInput.SelectionExtensionAbility.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.selectionInput.SelectionExtensionContext.d.ts Difference: BasicServicesKit | api/@ohos.selectionInput.SelectionExtensionContext.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.selectionInput.selectionManager.d.ts Difference: BasicServicesKit | api/@ohos.selectionInput.selectionManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.selectionInput.SelectionPanel.d.ts Difference: BasicServicesKit | api/@ohos.selectionInput.SelectionPanel.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.settingsLite.d.ts Difference: BasicServicesKit | api/@ohos.settingsLite.d.ts |
