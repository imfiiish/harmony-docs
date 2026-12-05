---
title: "@ohos.enterprise.deviceControl (Device Control Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-devicecontrol
fileName: js-apis-enterprise-devicecontrol
lang: en
section: "Guides and API references > API references > System > Basic Functions > MDM Kit > ArkTS APIs"
updated: "2026-12-02 12:01:55"
---
# @ohos.enterprise.deviceControl (Device Control Management)

This module provides device control capabilities for enterprise device management scenarios. Administrators can remotely control devices through this module, including operations such as device restart, shutdown, screen lock, and factory reset, helping enterprises achieve unified device management and security control.

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

The APIs of this module can be called only by a device administrator application that is enabled. For details, see [MDM Kit Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-guide).

#### Modules to Import

```
import { deviceControl } from '@kit.MDMKit';
```

#### deviceControl.operateDevice

operateDevice(admin: Want, operate: string, addition?: string): void

Allows administrators to perform operations such as factory reset, restart, shutdown, and screen lock on devices. For example, in enterprise device management scenarios, administrators can remotely control employee devices to perform factory reset, restart, shutdown, or screen lock operations.

**Required permissions**: ohos.permission.ENTERPRISE_OPERATE_DEVICE

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| operate | string | Yes | Operation to be performed, which can be any of the following: Only the following operations are supported: - **resetFactory**: restore device factory settings. After this API is called, the device will be restored to factory settings immediately. Once the restoration is complete, all device data will be erased and cannot be restored. To protect against data loss caused by potential application attacks, enterprises should implement robust security measures for their applications. If factory reset has been disabled via [setDisallowedPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-restrictions#restrictionssetdisallowedpolicydeprecated), enable it first. - **reboot**: restart devices. - **shutDown**: shut down devices. - **lockScreen**: lock the device screen. - **lockDevice**: lock devices. Once this capability is enabled, the device screen will be unusable and physical buttons will become unresponsive. Only lock screen text customization is supported; interactive features cannot be customized on the lock screen. During development, an "emergency escape route" must be reserved and verified before deploying device lock policies. You are advised to maintain the hdc and remote communication capabilities during development to allow for device unlocking via hdc commands or remote push capability. If you need to support custom behaviors when the screen is locked, it is advised to use the [setAllowedKioskApps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanagersetallowedkioskapps20) API to enable the [Kiosk mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-kioskmanager#kioskmanagerenterkioskmode). - **unlockDevice**: unlock devices. Prior to API version 21, device lock and unlock are available only on PCs/2-in-1 devices. Since API version 21, support has been extended to phones and tablets. |
| addition | string | No | Additional parameter for the operation. If **operate** is set to **lockDevice**, this parameter indicates the description displayed after the screen is locked. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { deviceControl } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace it as required.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace the parameters as required.
  deviceControl.operateDevice(wantTemp, 'resetFactory');
} catch (err) {
  console.error(`Failed to reset factory. Code is ${err.code}, message is ${err.message}`);
}
```

#### deviceControl.operateDevice

operateDevice(admin: Want, operation: Operation, addition?: string): void

Allows administrators to operate devices. For example, in enterprise device management scenarios, administrators can remotely control employee devices to perform operations such as disk erasure, reset to factory settings, restart, power off, screen lock, device lock, or device unlock.

**Since:** 26.0.0

**Required permissions**: ohos.permission.ENTERPRISE_OPERATE_DEVICE

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| operation | [Operation](#operation) | Yes | Operation to be performed, which can be any of the following: |
| addition | string | No | Additional parameter for the operation. When the operation type is disk erasure, this parameter is the sandbox path of an image. If information needs to be displayed to the user after the disk erasure succeeds, set this parameter to pass the information. The image must be smaller than 5 KB (a QR code image is recommended). The length limit is 1024 bytes. When the operation type is device lock, this parameter indicates the description displayed after the screen is locked. For other operation types, this parameter is not required currently. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200010 | A conflict policy has been configured. |
| 9200012 | Parameter verification failed. |
| 9201048 | Failed to operate the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { deviceControl } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace it as required.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

let filePath: string = '/test.png';

try {
  // Replace the parameters as required.
  deviceControl.operateDevice(wantTemp, deviceControl.Operation.DISK_ERASURE, filePath);
} catch (err) {
  console.error(`Failed to disk erase. Code is ${err.code}, message is ${err.message}`);
}
```

#### Operation

Defines the device operation.

**Since:** 26.0.0

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| DISK_ERASURE | 0 | Disk erasure. After this API is called, the device immediately performs a disk erasure operation. Once completed, all data on the device will be erased and cannot be recovered. To protect against data loss caused by potential application attacks, enterprises should implement robust security measures for their applications. It is support only on PCs/2-in-1 devices. |
| RESET_FACTORY | 1 | Restores the device to factory settings. After the API is called, the device is restored to factory settings immediately. After the restoration is complete, all data on the device is erased and cannot be recovered. Enterprises must design applications securely to prevent enterprise data loss caused by application attacks. If factory reset has been disabled through the [setDisallowedPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-restrictions#restrictionssetdisallowedpolicy24) API, the restriction must be removed first. **Since:** 26.0.1 |
| REBOOT | 2 | Restarts the device. **Since:** 26.0.1 |
| SHUT_DOWN | 3 | Powers off the device. **Since:** 26.0.1 |
| LOCK_SCREEN | 4 | Locks the device screen. **Since:** 26.0.1 |
| LOCK_DEVICE | 5 | Locks the device. After this capability is used, the device screen becomes unusable and the keys do not respond. Only lock screen text customization is supported, and interactive functions cannot be customized on the lock screen. During development, an escape channel must be reserved before the device lock policy is delivered, and the escape channel must be verified to work properly. It is recommended to retain the hdc capability and remote communication capability during development, so that the device unlock function can be triggered through hdc commands or the remote push capability. If custom behavior needs to be supported while the screen is locked, it is recommended to use the [setAllowedKioskApps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanagersetallowedkioskapps20) API to configure Kiosk mode support, and use the [enterKioskMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-kioskmanager#kioskmanagerenterkioskmode) API to enter Kiosk mode. **Since:** 26.0.1 |
| UNLOCK_DEVICE | 6 | Unlocks the device. After the API is called, the device is unlocked and the user can operate the device normally. **Since:** 26.0.1 |
