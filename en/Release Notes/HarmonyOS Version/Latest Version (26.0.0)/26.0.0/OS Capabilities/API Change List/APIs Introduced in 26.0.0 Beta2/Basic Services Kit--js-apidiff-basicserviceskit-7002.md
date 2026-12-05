---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-7002
fileName: js-apidiff-basicserviceskit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name：print； API declaration：function print(files: Array<string>, callback: AsyncCallback<PrintTask>): void; Difference：NA | Class Name：print； API declaration：function print(files: Array<string>, callback: AsyncCallback<PrintTask>): void; Difference：26.0.0 | api/@ohos.print.d.ts |
| API deprecated version changed | Class Name：print； API declaration：function print(files: Array<string>): Promise<PrintTask>; Difference：NA | Class Name：print； API declaration：function print(files: Array<string>): Promise<PrintTask>; Difference：26.0.0 | api/@ohos.print.d.ts |
| API deprecated version changed | Class Name：settings； API declaration：function enableAirplaneMode(enable: boolean, callback: AsyncCallback<void>): void; Difference：NA | Class Name：settings； API declaration：function enableAirplaneMode(enable: boolean, callback: AsyncCallback<void>): void; Difference：26.0.0 | api/@ohos.settings.d.ts |
| API deprecated version changed | Class Name：settings； API declaration：function enableAirplaneMode(enable: boolean): Promise<void>; Difference：NA | Class Name：settings； API declaration：function enableAirplaneMode(enable: boolean): Promise<void>; Difference：26.0.0 | api/@ohos.settings.d.ts |
| API deprecated version changed | Class Name：settings； API declaration：function canShowFloating(callback: AsyncCallback<boolean>): void; Difference：NA | Class Name：settings； API declaration：function canShowFloating(callback: AsyncCallback<boolean>): void; Difference：26.0.0 | api/@ohos.settings.d.ts |
| API deprecated version changed | Class Name：settings； API declaration：function canShowFloating(): Promise<boolean>; Difference：NA | Class Name：settings； API declaration：function canShowFloating(): Promise<boolean>; Difference：26.0.0 | api/@ohos.settings.d.ts |
| API deprecated version changed | Class Name：settings； API declaration：function getUriSync(name: string): string; Difference：NA | Class Name：settings； API declaration：function getUriSync(name: string): string; Difference：26.0.0 | api/@ohos.settings.d.ts |
| Error code added | Class Name：AccountManager； API declaration：getOsAccountLocalIdForDomain(domainInfo: DomainAccountInfo, callback: AsyncCallback<number>): void; Difference：NA | Class Name：AccountManager； API declaration：getOsAccountLocalIdForDomain(domainInfo: DomainAccountInfo, callback: AsyncCallback<number>): void; Difference：12300003 | api/@ohos.account.osAccount.d.ts |
| Error code added | Class Name：AccountManager； API declaration：getOsAccountLocalIdForDomain(domainInfo: DomainAccountInfo): Promise<number>; Difference：NA | Class Name：AccountManager； API declaration：getOsAccountLocalIdForDomain(domainInfo: DomainAccountInfo): Promise<number>; Difference：12300003 | api/@ohos.account.osAccount.d.ts |
| Error code added | Class Name：Task； API declaration：on(event: 'progress', callback: (progress: Progress) => void): void; Difference：NA | Class Name：Task； API declaration：on(event: 'progress', callback: (progress: Progress) => void): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：off(event: 'progress', callback?: (progress: Progress) => void): void; Difference：NA | Class Name：Task； API declaration：off(event: 'progress', callback?: (progress: Progress) => void): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：on(event: 'completed', callback: (progress: Progress) => void): void; Difference：NA | Class Name：Task； API declaration：on(event: 'completed', callback: (progress: Progress) => void): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：off(event: 'completed', callback?: (progress: Progress) => void): void; Difference：NA | Class Name：Task； API declaration：off(event: 'completed', callback?: (progress: Progress) => void): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：on(event: 'failed', callback: (progress: Progress) => void): void; Difference：NA | Class Name：Task； API declaration：on(event: 'failed', callback: (progress: Progress) => void): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：off(event: 'failed', callback?: (progress: Progress) => void): void; Difference：NA | Class Name：Task； API declaration：off(event: 'failed', callback?: (progress: Progress) => void): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：pause(callback: AsyncCallback<void>): void; Difference：NA | Class Name：Task； API declaration：pause(callback: AsyncCallback<void>): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：pause(): Promise<void>; Difference：NA | Class Name：Task； API declaration：pause(): Promise<void>; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：resume(callback: AsyncCallback<void>): void; Difference：NA | Class Name：Task； API declaration：resume(callback: AsyncCallback<void>): void; Difference：21900005 | api/@ohos.request.d.ts |
| Error code added | Class Name：Task； API declaration：resume(): Promise<void>; Difference：NA | Class Name：Task； API declaration：resume(): Promise<void>; Difference：21900005 | api/@ohos.request.d.ts |
| Error code deleted | Class Name：AccountManager； API declaration：getCurrentOsAccount(callback: AsyncCallback<OsAccountInfo>): void; Difference：401 | Class Name：AccountManager； API declaration：getCurrentOsAccount(callback: AsyncCallback<OsAccountInfo>): void; Difference：NA | api/@ohos.account.osAccount.d.ts |
| Error code changed | Class Name：AppAccountManager； API declaration：setAppAccess(name: string, bundleName: string, isAccessible: boolean, callback: AsyncCallback<void>): void; Difference：12300001,12300002,12300003,12400005,401 | Class Name：AppAccountManager； API declaration：setAppAccess(name: string, bundleName: string, isAccessible: boolean, callback: AsyncCallback<void>): void; Difference：12300001,12300002,12300003,12400001,12400005 | api/@ohos.account.appAccount.d.ts |
| Error code changed | Class Name：AppAccountManager； API declaration：setAppAccess(name: string, bundleName: string, isAccessible: boolean): Promise<void>; Difference：12300001,12300002,12300003,12400005,401 | Class Name：AppAccountManager； API declaration：setAppAccess(name: string, bundleName: string, isAccessible: boolean): Promise<void>; Difference：12300001,12300002,12300003,12400001,12400005 | api/@ohos.account.appAccount.d.ts |
| Error code changed | Class Name：AppAccountManager； API declaration：getAccountsByOwner(owner: string, callback: AsyncCallback<Array<AppAccountInfo>>): void; Difference：12300001,12300002,401 | Class Name：AppAccountManager； API declaration：getAccountsByOwner(owner: string, callback: AsyncCallback<Array<AppAccountInfo>>): void; Difference：12300001,12300002,12400001 | api/@ohos.account.appAccount.d.ts |
| Error code changed | Class Name：AppAccountManager； API declaration：getAccountsByOwner(owner: string): Promise<Array<AppAccountInfo>>; Difference：12300001,12300002,401 | Class Name：AppAccountManager； API declaration：getAccountsByOwner(owner: string): Promise<Array<AppAccountInfo>>; Difference：12300001,12300002,12400001 | api/@ohos.account.appAccount.d.ts |
| Error code changed | Class Name：AppAccountManager； API declaration：on(type: 'accountChange', owners: Array<string>, callback: Callback<Array<AppAccountInfo>>): void; Difference：12300001,12300002,401 | Class Name：AppAccountManager； API declaration：on(type: 'accountChange', owners: Array<string>, callback: Callback<Array<AppAccountInfo>>): void; Difference：12300001,12300002,12400001 | api/@ohos.account.appAccount.d.ts |
| Error code changed | Class Name：AppAccountManager； API declaration：setAuthTokenVisibility(name: string, authType: string, bundleName: string, isVisible: boolean, callback: AsyncCallback<void>): void; Difference：12300001,12300002,12300003,12300107,12400005,401 | Class Name：AppAccountManager； API declaration：setAuthTokenVisibility(name: string, authType: string, bundleName: string, isVisible: boolean, callback: AsyncCallback<void>): void; Difference：12300001,12300002,12300003,12300107,12400001,12400005 | api/@ohos.account.appAccount.d.ts |
| Error code changed | Class Name：AppAccountManager； API declaration：setAuthTokenVisibility(name: string, authType: string, bundleName: string, isVisible: boolean): Promise<void>; Difference：12300001,12300002,12300003,12300107,12400005,401 | Class Name：AppAccountManager； API declaration：setAuthTokenVisibility(name: string, authType: string, bundleName: string, isVisible: boolean): Promise<void>; Difference：12300001,12300002,12300003,12300107,12400001,12400005 | api/@ohos.account.appAccount.d.ts |
| Permission changed | Class Name：AccountManager； API declaration：getCurrentOsAccount(callback: AsyncCallback<OsAccountInfo>): void; Difference：ohos.permission.MANAGE_LOCAL_ACCOUNTS or ohos.permission.GET_LOCAL_ACCOUNTS | Class Name：AccountManager； API declaration：getCurrentOsAccount(callback: AsyncCallback<OsAccountInfo>): void; Difference：ohos.permission.MANAGE_LOCAL_ACCOUNTS or ohos.permission.GET_LOCAL_ACCOUNTS [since 10] | api/@ohos.account.osAccount.d.ts |
| Permission changed | Class Name：AccountManager； API declaration：getCurrentOsAccount(): Promise<OsAccountInfo>; Difference：ohos.permission.MANAGE_LOCAL_ACCOUNTS or ohos.permission.GET_LOCAL_ACCOUNTS | Class Name：AccountManager； API declaration：getCurrentOsAccount(): Promise<OsAccountInfo>; Difference：ohos.permission.MANAGE_LOCAL_ACCOUNTS or ohos.permission.GET_LOCAL_ACCOUNTS [since 10] | api/@ohos.account.osAccount.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace serial Difference：declare namespace serial | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：serial； API declaration：function getSerialPortList(): Promise<SerialPort[]>; Difference：function getSerialPortList(): Promise<SerialPort[]>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：serial； API declaration：interface SerialPort Difference：interface SerialPort | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：readonly portInfo: SerialPortInfo; Difference：readonly portInfo: SerialPortInfo; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：open(config?: SerialConfigs): Promise<void>; Difference：open(config?: SerialConfigs): Promise<void>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：close(): Promise<void>; Difference：close(): Promise<void>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：write(data: Uint8Array, timeout?: number): Promise<number>; Difference：write(data: Uint8Array, timeout?: number): Promise<number>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：onDataRead(callback: Callback<Uint8Array>): void; Difference：onDataRead(callback: Callback<Uint8Array>): void; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：offDataRead(callback?: Callback<Uint8Array>): void; Difference：offDataRead(callback?: Callback<Uint8Array>): void; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：flush(): Promise<void>; Difference：flush(): Promise<void>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：drain(): Promise<void>; Difference：drain(): Promise<void>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：setRts(enable: boolean): Promise<void>; Difference：setRts(enable: boolean): Promise<void>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：getCts(): Promise<boolean>; Difference：getCts(): Promise<boolean>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：sendBrk(): Promise<void>; Difference：sendBrk(): Promise<void>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：onDisconnect(callback: Callback<void>): void; Difference：onDisconnect(callback: Callback<void>): void; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：offDisconnect(callback?: Callback<void>): void; Difference：offDisconnect(callback?: Callback<void>): void; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：setDtr(enable: boolean): Promise<void>; Difference：setDtr(enable: boolean): Promise<void>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPort； API declaration：getDsr(): Promise<boolean>; Difference：getDsr(): Promise<boolean>; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：serial； API declaration：interface SerialPortInfo Difference：interface SerialPortInfo | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPortInfo； API declaration：portName: string; Difference：portName: string; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPortInfo； API declaration：vendorId?: number; Difference：vendorId?: number; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPortInfo； API declaration：productId?: number; Difference：productId?: number; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialPortInfo； API declaration：manufacturer?: string; Difference：manufacturer?: string; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：serial； API declaration：enum DataBits Difference：enum DataBits | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：DataBits； API declaration：FIVE = 5 Difference：FIVE = 5 | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：DataBits； API declaration：SIX = 6 Difference：SIX = 6 | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：DataBits； API declaration：SEVEN = 7 Difference：SEVEN = 7 | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：DataBits； API declaration：EIGHT = 8 Difference：EIGHT = 8 | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：serial； API declaration：enum StopBits Difference：enum StopBits | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：StopBits； API declaration：ONE = 1 Difference：ONE = 1 | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：StopBits； API declaration：TWO = 2 Difference：TWO = 2 | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：serial； API declaration：enum Parity Difference：enum Parity | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：Parity； API declaration：NONE = 'none' Difference：NONE = 'none' | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：Parity； API declaration：EVEN = 'even' Difference：EVEN = 'even' | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：Parity； API declaration：ODD = 'odd' Difference：ODD = 'odd' | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：Parity； API declaration：MARK = 'mark' Difference：MARK = 'mark' | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：Parity； API declaration：SPACE = 'space' Difference：SPACE = 'space' | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：serial； API declaration：interface SerialConfigs Difference：interface SerialConfigs | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：baudRate?: number; Difference：baudRate?: number; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：dataBits?: DataBits; Difference：dataBits?: DataBits; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：stopBits?: StopBits; Difference：stopBits?: StopBits; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：parity?: Parity; Difference：parity?: Parity; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：rtscts?: boolean; Difference：rtscts?: boolean; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：xon?: boolean; Difference：xon?: boolean; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：xoff?: boolean; Difference：xoff?: boolean; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：SerialConfigs； API declaration：xany?: boolean; Difference：xany?: boolean; | api/@ohos.busManager.serial.d.ts |
| API added | NA | Class Name：global； API declaration：export default class PrintExtensionContext Difference：export default class PrintExtensionContext | api/application/PrintExtensionContext.d.ts |
| API added | NA | Class Name：Support； API declaration：COMMON_EVENT_VOLUME_DECRYPTED = 'usual.event.VOLUME_DECRYPTED' Difference：COMMON_EVENT_VOLUME_DECRYPTED = 'usual.event.VOLUME_DECRYPTED' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name：Support； API declaration：COMMON_EVENT_VOLUME_ENCRYPTED = 'usual.event.VOLUME_ENCRYPTED' Difference：COMMON_EVENT_VOLUME_ENCRYPTED = 'usual.event.VOLUME_ENCRYPTED' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name：Support； API declaration：COMMON_EVENT_VOLUME_ENCRYPTION_POLICY_SET = 'usual.event.VOLUME_ENCRYPTION_POLICY_SET' Difference：COMMON_EVENT_VOLUME_ENCRYPTION_POLICY_SET = 'usual.event.VOLUME_ENCRYPTION_POLICY_SET' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name：Support； API declaration：COMMON_EVENT_SKILL_CHANGED = 'usual.event.SKILL_CHANGED' Difference：COMMON_EVENT_SKILL_CHANGED = 'usual.event.SKILL_CHANGED' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name：PrintJob； API declaration：vendorOptions?: string; Difference：vendorOptions?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name：PrintJobData； API declaration：vendorOptions?: string; Difference：vendorOptions?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name：PrinterCapabilities； API declaration：vendorPrinterPrefAbility?: string; Difference：vendorPrinterPrefAbility?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name：PrinterCapabilities； API declaration：vendorJobAttrAbility?: string; Difference：vendorJobAttrAbility?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name：PrinterPreferences； API declaration：vendorOptions?: string; Difference：vendorOptions?: string; | api/@ohos.print.d.ts |
| API added | NA | Class Name：PrintExtensionAbility； API declaration：context: PrintExtensionContext; Difference：context: PrintExtensionContext; | api/@ohos.app.ability.PrintExtensionAbility.d.ts |
| API added | NA | Class Name：cacheDownload； API declaration：interface TimeoutOptions Difference：interface TimeoutOptions | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：TimeoutOptions； API declaration：networkCheckTimeout?: number; Difference：networkCheckTimeout?: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：TimeoutOptions； API declaration：httpTotalTimeout?: number; Difference：httpTotalTimeout?: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：cacheDownload； API declaration：interface RetryOptions Difference：interface RetryOptions | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：RetryOptions； API declaration：maxRetryCount?: number; Difference：maxRetryCount?: number; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：CacheDownloadOptions； API declaration：retry?: RetryOptions; Difference：retry?: RetryOptions; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：CacheDownloadOptions； API declaration：timeout?: TimeoutOptions; Difference：timeout?: TimeoutOptions; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：cacheDownload； API declaration：function setGlobalRetryOptions(options?: RetryOptions): void; Difference：function setGlobalRetryOptions(options?: RetryOptions): void; | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name：cacheDownload； API declaration：function setGlobalTimeoutOptions(options?: TimeoutOptions): void; Difference：function setGlobalTimeoutOptions(options?: TimeoutOptions): void; | api/@ohos.request.cacheDownload.d.ts |
| Initial version changed | Class Name：commonEventManager； API declaration：export type CommonEventSubscribeInfo = _CommonEventSubscribeInfo; Difference：11 | Class Name：commonEventManager； API declaration：export type CommonEventSubscribeInfo = _CommonEventSubscribeInfo; Difference：10 | api/@ohos.commonEventManager.d.ts |
| Addedkit | Class Name：global； API declaration：api\commonEvent\commonEventSubscriber.d.ts Difference：NA | Class Name：global； API declaration：api\commonEvent\commonEventSubscriber.d.ts Difference：BasicServicesKit | api/commonEvent/commonEventSubscriber.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@ohos.busManager.serial.d.ts Difference：BasicServicesKit | api/@ohos.busManager.serial.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api\application\PrintExtensionContext.d.ts Difference：BasicServicesKit | api/application/PrintExtensionContext.d.ts |
