---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-6112
fileName: js-apidiff-mdmkit-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:11"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: systemManager; API declaration: function getInstallLocalEnterpriseAppEnabled(admin: Want): boolean; Difference: admin: Want | Class Name: systemManager; API declaration: function getInstallLocalEnterpriseAppEnabled(admin: Want \| null): boolean; Difference: admin: Want \| null | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function setInstallLocalEnterpriseAppEnabledForAccount(admin: Want, isEnable: boolean, accountId: number): void; Difference: function setInstallLocalEnterpriseAppEnabledForAccount(admin: Want, isEnable: boolean, accountId: number): void; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function getInstallLocalEnterpriseAppEnabledForAccount(admin: Want \| null, accountId: number): boolean; Difference: function getInstallLocalEnterpriseAppEnabledForAccount(admin: Want \| null, accountId: number): boolean; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function setActivationLockDisabled(admin: Want, isDisabled: boolean, credential?: string): Promise<void>; Difference: function setActivationLockDisabled(admin: Want, isDisabled: boolean, credential?: string): Promise<void>; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function isActivationLockDisabled(admin: Want): Promise<boolean>; Difference: function isActivationLockDisabled(admin: Want): Promise<boolean>; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: SettingsItem; API declaration: DEVICE_NAME = 0 Difference: DEVICE_NAME = 0 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: deviceSettings; API declaration: enum SettingsMenu Difference: enum SettingsMenu | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: ACCOUNT_ID = 0 Difference: ACCOUNT_ID = 0 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: WIFI = 1 Difference: WIFI = 1 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: WIFI_PROXY_SETTINGS = 2 Difference: WIFI_PROXY_SETTINGS = 2 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: WIFI_IP_SETTINGS = 3 Difference: WIFI_IP_SETTINGS = 3 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: BLUETOOTH = 4 Difference: BLUETOOTH = 4 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: NETWORK = 5 Difference: NETWORK = 5 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: MOBILE_NETWORK = 6 Difference: MOBILE_NETWORK = 6 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SUPER_DEVICE = 7 Difference: SUPER_DEVICE = 7 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: MORE_CONNECTIVITY_OPTIONS = 8 Difference: MORE_CONNECTIVITY_OPTIONS = 8 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: HOME_SCREEN_STYLE = 9 Difference: HOME_SCREEN_STYLE = 9 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: DISPLAY_BRIGHTNESS = 10 Difference: DISPLAY_BRIGHTNESS = 10 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SOUND_VIBRATION = 11 Difference: SOUND_VIBRATION = 11 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: NOTIFICATIONS = 12 Difference: NOTIFICATIONS = 12 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: BIOMETRICS_PASSWORD = 13 Difference: BIOMETRICS_PASSWORD = 13 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: APPS_AND_SERVICES = 14 Difference: APPS_AND_SERVICES = 14 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: BATTERY = 15 Difference: BATTERY = 15 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: STORAGE = 16 Difference: STORAGE = 16 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: PRIVACY_AND_SECURITY = 17 Difference: PRIVACY_AND_SECURITY = 17 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: DIGITAL_BALANCE = 18 Difference: DIGITAL_BALANCE = 18 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SMART_ASSISTANT = 19 Difference: SMART_ASSISTANT = 19 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: ACCESSIBILITY = 20 Difference: ACCESSIBILITY = 20 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SYSTEM = 21 Difference: SYSTEM = 21 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: ABOUT_DEVICE = 22 Difference: ABOUT_DEVICE = 22 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SYSTEM_NAVIGATION = 23 Difference: SYSTEM_NAVIGATION = 23 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: LANGUAGE_REGION = 24 Difference: LANGUAGE_REGION = 24 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: INPUT_METHODS = 25 Difference: INPUT_METHODS = 25 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: DATE_TIME = 26 Difference: DATE_TIME = 26 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: DATA_CLONE = 27 Difference: DATA_CLONE = 27 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: BACKUP_SETTINGS = 28 Difference: BACKUP_SETTINGS = 28 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: RESET = 29 Difference: RESET = 29 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SUPERHUB = 30 Difference: SUPERHUB = 30 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: USER_EXPERIENCE = 31 Difference: USER_EXPERIENCE = 31 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SCREEN_CAST = 32 Difference: SCREEN_CAST = 32 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: PRINTERS_SCANNERS = 33 Difference: PRINTERS_SCANNERS = 33 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: MOBILE_DATA = 34 Difference: MOBILE_DATA = 34 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: PERSONAL_HOTSPOT = 35 Difference: PERSONAL_HOTSPOT = 35 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SIM_MANAGEMENT = 36 Difference: SIM_MANAGEMENT = 36 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: AIRPLANE_MODE = 37 Difference: AIRPLANE_MODE = 37 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: MANAGE_DATA_USAGE = 38 Difference: MANAGE_DATA_USAGE = 38 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: VPN_SETTINGS = 39 Difference: VPN_SETTINGS = 39 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: TEXT_DISPLAY_SIZE = 40 Difference: TEXT_DISPLAY_SIZE = 40 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: APP_DUPLICATOR = 41 Difference: APP_DUPLICATOR = 41 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsMenu; API declaration: SEARCH = 42 Difference: SEARCH = 42 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: deviceSettings; API declaration: function addHiddenSettingsMenu(admin: Want, menusToHidden: Array<SettingsMenu>): void; Difference: function addHiddenSettingsMenu(admin: Want, menusToHidden: Array<SettingsMenu>): void; | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: deviceSettings; API declaration: function removeHiddenSettingsMenu(admin: Want, menusToHidden: Array<SettingsMenu>): void; Difference: function removeHiddenSettingsMenu(admin: Want, menusToHidden: Array<SettingsMenu>): void; | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: deviceSettings; API declaration: function getHiddenSettingsMenu(admin: Want): Array<SettingsMenu>; Difference: function getHiddenSettingsMenu(admin: Want): Array<SettingsMenu>; | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: restrictions; API declaration: enum FeatureForDevice Difference: enum FeatureForDevice | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name: FeatureForDevice; API declaration: WIFI_P2P = 0 Difference: WIFI_P2P = 0 | api/@ohos.enterprise.restrictions.d.ts |
