---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-6001
fileName: js-apidiff-mdmkit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:12"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API model switched | Class Name: accountManager; API declaration: interface DomainAccountPolicy Difference: NA | Class Name: accountManager; API declaration: interface DomainAccountPolicy Difference: stagemodelonly | api/@ohos.enterprise.accountManager.d.ts |
| API model switched | Class Name: DomainAccountPolicy; API declaration: authenticationValidityPeriod?: number; Difference: NA | Class Name: DomainAccountPolicy; API declaration: authenticationValidityPeriod?: number; Difference: stagemodelonly | api/@ohos.enterprise.accountManager.d.ts |
| API model switched | Class Name: DomainAccountPolicy; API declaration: passwordValidityPeriod?: number; Difference: NA | Class Name: DomainAccountPolicy; API declaration: passwordValidityPeriod?: number; Difference: stagemodelonly | api/@ohos.enterprise.accountManager.d.ts |
| API model switched | Class Name: DomainAccountPolicy; API declaration: passwordExpirationNotification?: number; Difference: NA | Class Name: DomainAccountPolicy; API declaration: passwordExpirationNotification?: number; Difference: stagemodelonly | api/@ohos.enterprise.accountManager.d.ts |
| API added | NA | Class Name: bluetoothManager; API declaration: function turnOnBluetooth(admin: Want): void; Difference: function turnOnBluetooth(admin: Want): void; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name: bluetoothManager; API declaration: function turnOffBluetooth(admin: Want): void; Difference: function turnOffBluetooth(admin: Want): void; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name: bluetoothManager; API declaration: function addDisallowedBluetoothDevices(admin: Want, deviceIds: Array<string>): void; Difference: function addDisallowedBluetoothDevices(admin: Want, deviceIds: Array<string>): void; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name: bluetoothManager; API declaration: function removeDisallowedBluetoothDevices(admin: Want, deviceIds: Array<string>): void; Difference: function removeDisallowedBluetoothDevices(admin: Want, deviceIds: Array<string>): void; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name: bluetoothManager; API declaration: function getDisallowedBluetoothDevices(admin: Want): Array<string>; Difference: function getDisallowedBluetoothDevices(admin: Want): Array<string>; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: interface Resource Difference: interface Resource | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: Resource; API declaration: bundleName: string; Difference: bundleName: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: Resource; API declaration: moduleName: string; Difference: moduleName: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: Resource; API declaration: id: number; Difference: id: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: interface BundleInfo Difference: interface BundleInfo | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly name: string; Difference: readonly name: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly vendor: string; Difference: readonly vendor: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly versionCode: number; Difference: readonly versionCode: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly versionName: string; Difference: readonly versionName: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly minCompatibleVersionCode: number; Difference: readonly minCompatibleVersionCode: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly targetVersion: number; Difference: readonly targetVersion: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly appInfo: ApplicationInfo; Difference: readonly appInfo: ApplicationInfo; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly signatureInfo: SignatureInfo; Difference: readonly signatureInfo: SignatureInfo; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly installTime: number; Difference: readonly installTime: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly updateTime: number; Difference: readonly updateTime: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly appIndex: number; Difference: readonly appIndex: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfo; API declaration: readonly firstInstallTime?: number; Difference: readonly firstInstallTime?: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: interface SignatureInfo Difference: interface SignatureInfo | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: SignatureInfo; API declaration: readonly appId: string; Difference: readonly appId: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: SignatureInfo; API declaration: readonly fingerprint: string; Difference: readonly fingerprint: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: SignatureInfo; API declaration: readonly appIdentifier: string; Difference: readonly appIdentifier: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: SignatureInfo; API declaration: readonly certificate?: string; Difference: readonly certificate?: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: interface ApplicationInfo Difference: interface ApplicationInfo | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly name: string; Difference: readonly name: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly description: string; Difference: readonly description: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly descriptionId: number; Difference: readonly descriptionId: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly enabled: boolean; Difference: readonly enabled: boolean; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly label: string; Difference: readonly label: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly labelId: number; Difference: readonly labelId: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly icon: string; Difference: readonly icon: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly iconId: number; Difference: readonly iconId: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly process: string; Difference: readonly process: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly codePath: string; Difference: readonly codePath: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly removable: boolean; Difference: readonly removable: boolean; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly accessTokenId: number; Difference: readonly accessTokenId: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly uid: number; Difference: readonly uid: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly iconResource: Resource; Difference: readonly iconResource: Resource; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly labelResource: Resource; Difference: readonly labelResource: Resource; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly descriptionResource: Resource; Difference: readonly descriptionResource: Resource; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly appDistributionType: string; Difference: readonly appDistributionType: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly appProvisionType: string; Difference: readonly appProvisionType: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly systemApp: boolean; Difference: readonly systemApp: boolean; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly debug: boolean; Difference: readonly debug: boolean; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly dataUnclearable: boolean; Difference: readonly dataUnclearable: boolean; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly nativeLibraryPath: string; Difference: readonly nativeLibraryPath: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly appIndex: number; Difference: readonly appIndex: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly installSource: string; Difference: readonly installSource: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly releaseType: string; Difference: readonly releaseType: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: function getInstalledBundleList(admin: Want, accountId: number): Promise<Array<BundleInfo>>; Difference: function getInstalledBundleList(admin: Want, accountId: number): Promise<Array<BundleInfo>>; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function turnOnWifi(admin: Want, isForce: boolean): void; Difference: function turnOnWifi(admin: Want, isForce: boolean): void; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function turnOffWifi(admin: Want): void; Difference: function turnOffWifi(admin: Want): void; | api/@ohos.enterprise.wifiManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OtaUpdatePolicy; API declaration: disableSystemOtaUpdate?: boolean; Difference: disableSystemOtaUpdate?: boolean; | api/@ohos.enterprise.systemManager.d.ts |
