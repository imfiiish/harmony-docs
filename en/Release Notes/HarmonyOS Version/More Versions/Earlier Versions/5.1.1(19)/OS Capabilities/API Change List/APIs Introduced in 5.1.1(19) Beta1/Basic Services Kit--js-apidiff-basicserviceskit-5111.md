---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-5111
fileName: js-apidiff-basicserviceskit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name: CommonEventPublishData; API declaration: isSticky?: boolean; Difference: NA | Class Name: CommonEventPublishData; API declaration: isSticky?: boolean; Difference: ohos.permission.COMMONEVENT_STICKY | api/commonEvent/commonEventPublishData.d.ts |
| Permission changed | Class Name: settings; API declaration: function setValue(context: Context, name: string, value: string, domainName: string): Promise<boolean>; Difference: ohos.permission.MANAGE_SECURE_SETTINGS | Class Name: settings; API declaration: function setValue(context: Context, name: string, value: string, domainName: string): Promise<boolean>; Difference: ohos.permission.MANAGE_SECURE_SETTINGS or ohos.permission.MANAGE_SETTINGS | api/@ohos.settings.d.ts |
| Permission changed | Class Name: settings; API declaration: function setValue(context: Context, name: string, value: string, callback: AsyncCallback<boolean>): void; Difference: ohos.permission.MANAGE_SECURE_SETTINGS | Class Name: settings; API declaration: function setValue(context: Context, name: string, value: string, callback: AsyncCallback<boolean>): void; Difference: ohos.permission.MANAGE_SETTINGS | api/@ohos.settings.d.ts |
| Permission changed | Class Name: settings; API declaration: function setValue(context: Context, name: string, value: string): Promise<boolean>; Difference: ohos.permission.MANAGE_SECURE_SETTINGS | Class Name: settings; API declaration: function setValue(context: Context, name: string, value: string): Promise<boolean>; Difference: ohos.permission.MANAGE_SETTINGS | api/@ohos.settings.d.ts |
| Permission changed | Class Name: settings; API declaration: function setValueSync(context: Context, name: string, value: string, domainName: string): boolean; Difference: DEVICE_SHARED, USER_PROPRERTY ohos.permission.MANAGE_SETTINGS. or [USER_SECURE] ohos.permission.MANAGE_SECURE_SETTINGS. | Class Name: settings; API declaration: function setValueSync(context: Context, name: string, value: string, domainName: string): boolean; Difference: ohos.permission.MANAGE_SECURE_SETTINGS or ohos.permission.MANAGE_SETTINGS | api/@ohos.settings.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace serialManager Difference: declare namespace serialManager | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function getPortList(): Readonly<SerialPort>[]; Difference: function getPortList(): Readonly<SerialPort>[]; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function hasSerialRight(portId: number): boolean; Difference: function hasSerialRight(portId: number): boolean; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function requestSerialRight(portId: number): Promise<boolean>; Difference: function requestSerialRight(portId: number): Promise<boolean>; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function cancelSerialRight(portId: number): void; Difference: function cancelSerialRight(portId: number): void; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function open(portId: number): void; Difference: function open(portId: number): void; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function close(portId: number): void; Difference: function close(portId: number): void; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function getAttribute(portId: number): Readonly<SerialAttribute>; Difference: function getAttribute(portId: number): Readonly<SerialAttribute>; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function setAttribute(portId: number, attribute: SerialAttribute): void; Difference: function setAttribute(portId: number, attribute: SerialAttribute): void; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function read(portId: number, buffer: Uint8Array, timeout?: number): Promise<number>; Difference: function read(portId: number, buffer: Uint8Array, timeout?: number): Promise<number>; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function readSync(portId: number, buffer: Uint8Array, timeout?: number): number; Difference: function readSync(portId: number, buffer: Uint8Array, timeout?: number): number; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function write(portId: number, buffer: Uint8Array, timeout?: number): Promise<number>; Difference: function write(portId: number, buffer: Uint8Array, timeout?: number): Promise<number>; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: function writeSync(portId: number, buffer: Uint8Array, timeout?: number): number; Difference: function writeSync(portId: number, buffer: Uint8Array, timeout?: number): number; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: interface SerialPort Difference: interface SerialPort | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: SerialPort; API declaration: portId: number; Difference: portId: number; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: SerialPort; API declaration: deviceName: string; Difference: deviceName: string; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: interface SerialAttribute Difference: interface SerialAttribute | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: SerialAttribute; API declaration: baudRate: BaudRates; Difference: baudRate: BaudRates; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: SerialAttribute; API declaration: dataBits?: DataBits; Difference: dataBits?: DataBits; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: SerialAttribute; API declaration: parity?: Parity; Difference: parity?: Parity; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: SerialAttribute; API declaration: stopBits?: StopBits; Difference: stopBits?: StopBits; | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: enum BaudRates Difference: enum BaudRates | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_50 = 50 Difference: BAUDRATE_50 = 50 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_75 = 75 Difference: BAUDRATE_75 = 75 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_110 = 110 Difference: BAUDRATE_110 = 110 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_134 = 134 Difference: BAUDRATE_134 = 134 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_150 = 150 Difference: BAUDRATE_150 = 150 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_200 = 200 Difference: BAUDRATE_200 = 200 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_300 = 300 Difference: BAUDRATE_300 = 300 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_600 = 600 Difference: BAUDRATE_600 = 600 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_1200 = 1200 Difference: BAUDRATE_1200 = 1200 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_1800 = 1800 Difference: BAUDRATE_1800 = 1800 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_2400 = 2400 Difference: BAUDRATE_2400 = 2400 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_4800 = 4800 Difference: BAUDRATE_4800 = 4800 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_9600 = 9600 Difference: BAUDRATE_9600 = 9600 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_19200 = 19200 Difference: BAUDRATE_19200 = 19200 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_38400 = 38400 Difference: BAUDRATE_38400 = 38400 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_57600 = 57600 Difference: BAUDRATE_57600 = 57600 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_115200 = 115200 Difference: BAUDRATE_115200 = 115200 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_230400 = 230400 Difference: BAUDRATE_230400 = 230400 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_460800 = 460800 Difference: BAUDRATE_460800 = 460800 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_500000 = 500000 Difference: BAUDRATE_500000 = 500000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_576000 = 576000 Difference: BAUDRATE_576000 = 576000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_921600 = 921600 Difference: BAUDRATE_921600 = 921600 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_1000000 = 1000000 Difference: BAUDRATE_1000000 = 1000000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_1152000 = 1152000 Difference: BAUDRATE_1152000 = 1152000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_1500000 = 1500000 Difference: BAUDRATE_1500000 = 1500000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_2000000 = 2000000 Difference: BAUDRATE_2000000 = 2000000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_2500000 = 2500000 Difference: BAUDRATE_2500000 = 2500000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_3000000 = 3000000 Difference: BAUDRATE_3000000 = 3000000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_3500000 = 3500000 Difference: BAUDRATE_3500000 = 3500000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: BaudRates; API declaration: BAUDRATE_4000000 = 4000000 Difference: BAUDRATE_4000000 = 4000000 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: enum DataBits Difference: enum DataBits | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: DataBits; API declaration: DATABIT_8 = 8 Difference: DATABIT_8 = 8 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: DataBits; API declaration: DATABIT_7 = 7 Difference: DATABIT_7 = 7 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: DataBits; API declaration: DATABIT_6 = 6 Difference: DATABIT_6 = 6 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: DataBits; API declaration: DATABIT_5 = 5 Difference: DATABIT_5 = 5 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: enum Parity Difference: enum Parity | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: Parity; API declaration: PARITY_NONE = 0 Difference: PARITY_NONE = 0 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: Parity; API declaration: PARITY_ODD = 1 Difference: PARITY_ODD = 1 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: Parity; API declaration: PARITY_EVEN = 2 Difference: PARITY_EVEN = 2 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: Parity; API declaration: PARITY_MARK = 3 Difference: PARITY_MARK = 3 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: Parity; API declaration: PARITY_SPACE = 4 Difference: PARITY_SPACE = 4 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: serialManager; API declaration: enum StopBits Difference: enum StopBits | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: StopBits; API declaration: STOPBIT_1 = 0 Difference: STOPBIT_1 = 0 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: StopBits; API declaration: STOPBIT_2 = 1 Difference: STOPBIT_2 = 1 | api/@ohos.usbManager.serial.d.ts |
| API added | NA | Class Name: deviceInfo; API declaration: export enum PerformanceClassLevel Difference: export enum PerformanceClassLevel | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: PerformanceClassLevel; API declaration: CLASS_LEVEL_HIGH Difference: CLASS_LEVEL_HIGH | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: PerformanceClassLevel; API declaration: CLASS_LEVEL_MEDIUM Difference: CLASS_LEVEL_MEDIUM | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: PerformanceClassLevel; API declaration: CLASS_LEVEL_LOW Difference: CLASS_LEVEL_LOW | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: deviceInfo; API declaration: const performanceClass: PerformanceClassLevel; Difference: const performanceClass: PerformanceClassLevel; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: PrintJobSubState; API declaration: PRINT_JOB_BLOCK_FILE_UPLOADING_ERROR = 30 Difference: PRINT_JOB_BLOCK_FILE_UPLOADING_ERROR = 30 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrintErrorCode; API declaration: E_PRINT_TOO_MANY_FILES = 13100010 Difference: E_PRINT_TOO_MANY_FILES = 13100010 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function getAddedPrinters(): Promise<Array<string>>; Difference: function getAddedPrinters(): Promise<Array<string>>; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: interface PrinterPreferences Difference: interface PrinterPreferences | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultDuplexMode?: PrintDuplexMode; Difference: defaultDuplexMode?: PrintDuplexMode; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultPrintQuality?: PrintQuality; Difference: defaultPrintQuality?: PrintQuality; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultMediaType?: string; Difference: defaultMediaType?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultPageSizeId?: string; Difference: defaultPageSizeId?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: defaultOrientation?: PrintOrientationMode; Difference: defaultOrientation?: PrintOrientationMode; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: borderless?: boolean; Difference: borderless?: boolean; | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterPreferences; API declaration: options?: string; Difference: options?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: enum PrinterEvent Difference: enum PrinterEvent | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterEvent; API declaration: PRINTER_EVENT_ADDED = 0 Difference: PRINTER_EVENT_ADDED = 0 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterEvent; API declaration: PRINTER_EVENT_DELETED = 1 Difference: PRINTER_EVENT_DELETED = 1 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterEvent; API declaration: PRINTER_EVENT_STATE_CHANGED = 2 Difference: PRINTER_EVENT_STATE_CHANGED = 2 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterEvent; API declaration: PRINTER_EVENT_INFO_CHANGED = 3 Difference: PRINTER_EVENT_INFO_CHANGED = 3 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterEvent; API declaration: PRINTER_EVENT_PREFERENCE_CHANGED = 4 Difference: PRINTER_EVENT_PREFERENCE_CHANGED = 4 | api/@ohos.print.d.ts |
| API added | NA | Class Name: PrinterEvent; API declaration: PRINTER_EVENT_LAST_USED_PRINTER_CHANGED = 5 Difference: PRINTER_EVENT_LAST_USED_PRINTER_CHANGED = 5 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: enum DefaultPrinterType Difference: enum DefaultPrinterType | api/@ohos.print.d.ts |
| API added | NA | Class Name: DefaultPrinterType; API declaration: DEFAULT_PRINTER_TYPE_SET_BY_USER = 0 Difference: DEFAULT_PRINTER_TYPE_SET_BY_USER = 0 | api/@ohos.print.d.ts |
| API added | NA | Class Name: DefaultPrinterType; API declaration: DEFAULT_PRINTER_TYPE_LAST_USED_PRINTER = 1 Difference: DEFAULT_PRINTER_TYPE_LAST_USED_PRINTER = 1 | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: type PrinterChangeCallback = (event: PrinterEvent, printerInformation: PrinterInformation) => void; Difference: type PrinterChangeCallback = (event: PrinterEvent, printerInformation: PrinterInformation) => void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function on(type: 'printerChange', callback: PrinterChangeCallback): void; Difference: function on(type: 'printerChange', callback: PrinterChangeCallback): void; | api/@ohos.print.d.ts |
| API added | NA | Class Name: print; API declaration: function off(type: 'printerChange', callback?: PrinterChangeCallback): void; Difference: function off(type: 'printerChange', callback?: PrinterChangeCallback): void; | api/@ohos.print.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.usbManager.serial.d.ts Difference: BasicServicesKit | api/@ohos.usbManager.serial.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PrinterInformation; API declaration: preferences?: PrinterPreferences; Difference: preferences?: PrinterPreferences; | api/@ohos.print.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PrinterInformation; API declaration: alias?: string; Difference: alias?: string; | api/@ohos.print.d.ts |
