---
title: "@ohos.enterprise.restrictions (Restrictions)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-restrictions
fileName: js-apis-enterprise-restrictions
lang: en
section: "Guides and API references > API references > System > Basic Functions > MDM Kit > ArkTS APIs"
updated: "2026-12-02 12:02:00"
---
# @ohos.enterprise.restrictions (Restrictions)

This **restrictions** module provides APIs for disallowing general features of devices. You can globally disable and re-enable features such as Bluetooth, HDC, USB, Wi-Fi, cellular data, camera, and microphone.

**Use cases**

- In enterprise device management scenarios, administrators need to restrict functions on employee devices to prevent data leaks or unauthorized use.
- In Bring Your Own Device (BYOD) scenarios, the enterprise space needs to restrict device functions to comply with enterprise security policies.
- In device security control scenarios, specific functions need to be disabled to protect sensitive enterprise information.

**Problems that can be solved**

- Prevent employees from transferring sensitive enterprise data via Bluetooth, USB, or other means.
- Restrict device debugging capabilities (HDC) to enhance device security.
- Control network access (Wi-Fi, cellular data, and so on) to comply with enterprise network policies.
- Manage device multimedia capabilities (camera, microphone, and so on) to protect privacy and enterprise confidentiality

**Benefits**

- Enhance enterprise device security and reduces the risk of data leaks.
- Meet compliance requirements and align with security audit standards.
- Enable fine-grained device function control, balancing security and user experience.

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

The APIs of this module can be called only by a device administrator application that is enabled. For details, see [MDM Kit Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-guide).

#### Modules to Import

```
import { restrictions } from '@kit.MDMKit';
```

#### restrictions.setDisallowedPolicy(deprecated)

setDisallowedPolicy(admin: Want, feature: string, disallow: boolean): void

Disallows a feature.

This API is a device-level disabling policy and affects all users on the device. To set a disabling policy for a specific user, use the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated) API.

In a multi-MDM application scenario, the [Strict Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-1-security-first) rule applies.

**Since:** 12

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.setDisallowedPolicy](#restrictionssetdisallowedpolicy24)

**Required permissions:** ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS15+ or ohos.permission.ENTERPRISE_MANAGE_NETWORK (different features require different permissions; refer to Table 1 for details)

- Starting from API version 20, the ohos.permission.ENTERPRISE_MANAGE_NETWORK permission can be requested.

- Starting from API version 15, the ohos.permission.PERSONAL_MANAGE_RESTRICTIONS permission can be requested.

- For API version 14 and earlier, the ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS permission must be requested.

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | string | Yes | For features that can be set, see Table 1. **Note:** Since API version 15, applications granted with the ohos.permission.PERSONAL_MANAGE_RESTRICTIONS permission and activated as the [BDA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#byod-device-admin-bda) via [startAdminProvision](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagerstartadminprovision15) can use this API to set the following features: bluetooth, hdc, microphone, usb, wifi, tethering, and camera, screenshot, screenRecord, nearLink, resetFactory. Since API version 26.0.0, this API can also be used to set the mtpServer feature. |
| disallow | boolean | Yes | Whether to disallow the feature. The value **true** means to disallow the feature; the value **false** means the opposite. |

**Table 1 Supported features**

| Feature | Description | Required Permission |
| --- | --- | --- |
| bluetooth | Device Bluetooth capability. If a Bluetooth device blocklist or trustlist is configured via [addDisallowedBluetoothDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-bluetoothmanager#bluetoothmanageradddisallowedbluetoothdevices20) or [addAllowedBluetoothDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-bluetoothmanager#bluetoothmanageraddallowedbluetoothdevices), disabling Bluetooth via this API takes priority. The blocklist or trustlist will only take effect after Bluetooth is re-enabled. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| modifyDateTime | Device capability to modify system time. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| printer | Device printing capability, which is supported only on PCs/2-in-1 devices for API versions earlier than 23, and on PCs/2-in-1 devices, smartphones, and tablets for API version 23 and later versions. When this API has disabled the device printing capability, enabling printing for a specific user via the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated) API will not take effect. The printing capability remains disabled for that user. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| hdc | Capability for other devices to connect to and debug this device via HDC. Disabling this capability prevents external devices from connecting or debugging via HDC. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| microphone | Device microphone capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| fingerprint | Device fingerprint authentication capability. Calling this API will trigger a policy conflict if fingerprint authentication has already been disabled for a user via [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated). | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| usb | Device USB capability. After it is disabled, external USB devices cannot be used, that is, when the current device is in HOST mode, it cannot connect to other DEVICE devices. In the following six cases, disabling the device USB capability through this API again will report a policy conflict. 1) A USB device allowlist has been added through the [addAllowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageraddallowedusbdevices) API. 2) The USB storage device access policy has been set to read-only/disabled through the [setUsbStorageDeviceAccessPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetusbstoragedeviceaccesspolicy) API. 3) Disallowed USB device types have been added through the [addDisallowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageradddisallowedusbdevices14) API. 4) The USB storage device write capability of a user has been disabled through the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated) API. 5) USB-to-serial has been disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) API (with the feature parameter set to usbSerial). 6) External storage device mount interception has been enabled through the [setExternalStorageInterceptEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetexternalstorageinterceptenable) API. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| wifi | Device Wi-Fi capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| tethering14+ | Network tethering capability (the ability to share the device's internet connection with other devices, that is, hotspot sharing). | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| inactiveUserFreeze14+ | Capability of freezing inactive users. When this capability is disabled, non-**UIAbility** processes will generally not be frozen, and background tasks requested by **UIAbility** (such as transient tasks, continuous tasks, deferred tasks, or energy efficiency resources) will also not be frozen. Currently, this capability is supported only on PCs/2-in-1 devices. When the system switches to the enterprise space user, the personal space users are inactive users. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| camera14+ | Device camera capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| mtpClient18+ | MTP client capability (including read and write). Currently, it is supported only on PC/2in1 devices.Before configuring this feature, the device must be deployed commercially via HEM.MTP (Media Transfer Protocol) allows users to linearly access media files on mobile devices. When the MTP client write capability of a user has been disabled through [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated), disabling the MTP client capability through this API reports a policy conflict. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| mtpServer18+ | MTP server capability, currently supported only on phone and tablets. | Before API version 26.0.0: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS; Since API version 26.0.0: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| sambaClient20+ | samba client capability. Currently, it is supported only on PC/2in1 devices. samba is free software that implements the SMB protocol on Linux and UNIX systems, consisting of server and client programs. SMB (Server Message Block) is a communication protocol for sharing files and printers on a local area network, providing file and printer resource sharing services among different computers on the LAN. The SMB protocol is a client/server protocol through which a client can access shared file systems, printers, and other resources on a server. The control policy is loaded when the file manager is initialized. If the policy is delivered while the file manager is running, the file manager must be restarted for the policy to take effect. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| sambaServer20+ | Samba server capability, currently supported only on PC/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| backupAndRestore20+ | Backup and restore capability. If this feature is disabled, the **Settings** > **System** > **Backup & Restore** and **Settings** > **Cloud** options will be dimmed. Currently, this feature is supported only on phones and tablets. To completely disable the backup and restore capability, you are advised to call [applicationManager.addDisallowedRunningBundlesSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageradddisallowedrunningbundlessync) to disable applications with this feature, such as Backup & Restore, HiSuite, and Cloud. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| maintenanceMode20+ | Device maintenance mode capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| mms20+ | Multimedia Messaging Service (MMS) capability to receive and send multimedia messages. Currently, this feature is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| sms20+ | Short Messaging Service (SMS) capability to receive and send SMS messages. Currently, this feature is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| mobileData20+ | Cellular data capability, which is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_NETWORK |
| airplaneMode20+ | Airplane mode capability, which is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_NETWORK |
| vpn20+ | Virtual Private Network (VPN) capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| notification20+ | Device notification capability. After this capability is disabled, notifications sent by system applications and third-party applications will not be displayed. However, notification capabilities for system services are not affected. If this API is used to disable the device-level notification capability after an allowed notification bundle has already been set via [addAllowedNotificationBundles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageraddallowednotificationbundles), error code 9200010 will be thrown. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| nfc20+ | Near Field Communication (NFC) capability, which is supported only on phones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| privateSpace20+ | Privacy space creation capability, which is supported only on smartphones and tablets. This setting does not affect existing private spaces. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| telephoneCall20+ | Call capability. Disabling this feature blocks incoming or outgoing calls. Currently, this feature is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| appClone21+ | [Application clone capability](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone). When this feature is disabled, new application clones cannot be created. This feature is invalid for the application clone that has been created. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| externalStorageCard21+ | External storage capability. Disabling this feature prohibits the use of external storage and unmounts currently connected external storage. If files are in use during unmounting, unmounting may fail with error code 9200013. After external storage is disabled and then enabled again, you need to manually reconnect the external storage. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| randomMac21+ | Random MAC address capability for Wi-Fi connections. When this feature is disabled, only the device's physical MAC address can be used for Wi-Fi connections. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| unmuteDevice22+ | Device audio playback capability. When this feature is disabled, media playback will be muted, while [cellular calls](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-call-overview) remain unaffected. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| hdcRemote22+ | Capability of the device to debug other devices through HDC. Currently, this feature can be set only for PCs/2-in-1 devices. Disabling this capability prevents debugging smartphones, tablets, PCs, smart watches, and other devices via HDC. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| virtualService23+ | Device virtualization service capability, which refers to the system capability of running other operating system platforms (such as Linux and Windows) through virtualization technology by leveraging the redundancy of the device's hardware resources. If this capability is disabled, it is advised to uninstall all applications related to the virtualization service and prohibit their reinstallation. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| usbSerial24+ | Device USB-to-serial port capability. After the capability is disabled, external USB-to-serial port devices will be unavailable. A policy conflict occurs in the following scenarios: 1. A list of allowed USB devices has been configured via the [addAllowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageraddallowedusbdevices) API. 2. The USB device has been disabled via [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) (with the **feature** parameter set to **usb**). | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| screenshot | Device screen capture capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| screenRecord | Device screen recording capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| diskRecoveryKey | Recovery key export capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| nearLink | Device NearLink capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| developerMode14+ | Developer mode, which takes effect after the device is restarted. Currently, this mode is supported only on PCs/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| resetFactory18+ | Factory reset capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| remoteDesk20+ | Remote desktop capability. You can go to **My HUAWEI** > **Services** > **Quick services** > **Smart Diagnosis**, tap the icon in the upper right corner, and select **Remote Service** to check it. Currently, this feature is available only on phones, tablets, and PCs/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| remoteDiagnosis20+ | Remote diagnosis capability. You can go to **My HUAWEI** > **Services** > **Quick services** > **Smart Diagnosis**, tap the icon in the upper right corner, and select **Diagnostic Analysis** to check it. Currently, this feature is available only on phones, tablets, and PCs/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| otaUpdate20+ | System update capability in the public network environment. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200013 | The enterprise management policy has been successfully set, but the function has not taken effect in real time. Applicable versions: 21+ |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  restrictions.setDisallowedPolicy(wantTemp, 'printer', true);
  console.info('Succeeded in setting printer disabled');
} catch (err) {
  console.error(`Failed to set printer disabled. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getDisallowedPolicy(deprecated)

getDisallowedPolicy(admin: Want | null, feature: string): boolean

Queries whether a feature is disabled.

**Since:** 12

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.getDisallowedPolicy](#restrictionsgetdisallowedpolicy24)

**Required permissions:** ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS15+ or ohos.permission.ENTERPRISE_MANAGE_NETWORK (the required permission varies with the feature to be queried; refer to Table 2 for details)

- Since API version 20, the ohos.permission.ENTERPRISE_MANAGE_NETWORK permission can be applied for.

- Since API version 15, the ohos.permission.PERSONAL_MANAGE_RESTRICTIONS permission can be applied for.

- For API version 14 and earlier, the ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS permission is required.

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) \| null | Yes | Enterprise Device Management Extension component. The Want must contain the abilityName of the Enterprise Device Management Extension capability and the bundleName of the application where it resides. Before API version 20, this API is called to query whether a feature is disabled. When multiple MDM applications exist on the device, pass admin to query the policy set by the corresponding admin. Starting from API version 20, admin additionally supports passing null. When null is passed, the policy actually in effect on the entire device is queried. |
| feature | string | Yes | For features that can be queried, see Table 2. **Note:** Since API version 15, applications granted with the ohos.permission.PERSONAL_MANAGE_RESTRICTIONS permission and activated as the [BDA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#byod-device-admin-bda) via [startAdminProvision](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagerstartadminprovision15) can use this API to obtain the status of the following features: bluetooth, hdc, microphone, usb, wifi, tethering, and camera, screenshot, screenRecord, nearLink, resetFactory. Since API version 26.0.0, this API can also be used to obtain the status of the mtpServer feature. |

**Table 2** Features that can be queried

| Feature | Description | Required Permission |
| --- | --- | --- |
| bluetooth | Device Bluetooth capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| modifyDateTime | Device capability to modify system time. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| printer | Device printing capability, which is supported only on PCs/2-in-1 devices for API versions earlier than 23, and on PCs/2-in-1 devices, smartphones, and tablets for API version 23 and later versions. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| hdc | Capability for other devices to connect to and debug this device via HDC. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| microphone | Device microphone capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| fingerprint | Device fingerprint authentication capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| usb | Device USB capability. Disabling this capability prohibits the use of external USB devices (the device cannot act as a USB host to connect external devices). | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| wifi | Device Wi-Fi capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| tethering14+ | Network tethering capability (the ability to share the device's internet connection with other devices, that is, hotspot sharing). | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| inactiveUserFreeze14+ | Capability of freezing inactive users. When this capability is disabled, non-**UIAbility** processes will generally not be frozen, and background tasks requested by **UIAbility** (such as transient tasks, continuous tasks, deferred tasks, or energy efficiency resources) will also not be frozen. Currently, this capability is supported only on PCs/2-in-1 devices. When the system switches to the enterprise space user, the personal space users are inactive users. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| camera14+ | Device camera capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| mtpClient18+ | Media Transfer Protocol (MTP) client capability (including read and write capabilities), currently supported only on PC/2-in-1 devices. MTP allows users to linearly access media files on mobile devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| mtpServer18+ | MTP server capability, currently supported only on phone and tablets. | Before API version 26.0.0: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS; Since API version 26.0.0: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| sambaClient20+ | Samba client capability, currently supported only on PC/2-in-1 devices. Samba is a free software that implements the SMB protocol on Linux and UNIX systems, consisting of both server and client programs. Server Message Block (SMB) is a communication protocol for sharing files and printers over the local area network (LAN). It provides resource-sharing services, such as files and printers, among different computers within the LAN. As a client/server protocol, SMB allows clients to access shared resources hosted on servers. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| sambaServer20+ | Samba server capability, currently supported only on PC/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| backupAndRestore20+ | Backup and restore capability. If this feature is disabled, the **Settings** > **System** > **Backup & Restore** and **Settings** > **Cloud** options will be dimmed. Currently, this feature is supported only on phones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| maintenanceMode20+ | Device maintenance mode capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| mms20+ | Multimedia Messaging Service (MMS) capability to receive and send multimedia messages. Currently, this feature is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| sms20+ | Short Messaging Service (SMS) capability to receive and send SMS messages. Currently, this feature is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| mobileData20+ | Cellular data capability, which is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_NETWORK |
| airplaneMode20+ | Airplane mode capability, which is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_NETWORK |
| vpn20+ | Virtual Private Network (VPN) capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| notification20+ | Device notification capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| nfc20+ | Near Field Communication (NFC) capability, which is supported only on phones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| privateSpace20+ | Privacy space creation capability, which is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| telephoneCall20+ | Call capability. Disabling this feature blocks incoming or outgoing calls. Currently, this feature is supported only on smartphones and tablets. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| appClone21+ | [Application clone capability](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone). When this feature is disabled, new application clones cannot be created. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| externalStorageCard21+ | External storage capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| randomMac21+ | Random MAC address capability for Wi-Fi connections. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| unmuteDevice22+ | Device audio playback capability. When this feature is disabled, media playback will be muted, while [cellular calls](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-call-overview) remain unaffected. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| hdcRemote22+ | Capability of the device to debug other devices through HDC. Currently, this feature can be set only for PCs/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| virtualService23+ | Device virtualization service capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| usbSerial24+ | Device USB-to-serial port capability. After the capability is disabled, external USB-to-serial port devices will be unavailable. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| screenshot | Device screen capture capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| screenRecord | Device screen recording capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| diskRecoveryKey | Recovery key export capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| nearLink | Device NearLink capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| developerMode14+ | Developer mode, which takes effect after the device is restarted. Currently, this mode is supported only on PCs/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| resetFactory18+ | Factory reset capability. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS |
| remoteDesk20+ | Remote desktop capability. You can go to **My HUAWEI** > **Services** > **Quick services** > **Smart Diagnosis**, tap the icon in the upper right corner, and select **Remote Service** to check it. Currently, this feature is available only on phones, tablets, and PCs/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| remoteDiagnosis20+ | Remote diagnosis capability. You can go to **My HUAWEI** > **Services** > **Quick services** > **Smart Diagnosis**, tap the icon in the upper right corner, and select **Diagnostic Analysis** to check it. Currently, this feature is available only on phones, tablets, and PCs/2-in-1 devices. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |
| otaUpdate20+ | System update capability in the public network environment. | ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS |

**Return value**

| Type | Description |
| --- | --- |
| boolean | The value **true** means the feature is disallowed; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  let result: boolean = restrictions.getDisallowedPolicy(wantTemp, 'printer');
  console.info(`Succeeded in querying whether the printing function is disabled. Disabled status: ${result}`);
} catch (err) {
  console.error(`Failed to get printer disabled status. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.setDisallowedPolicyForAccount(deprecated)

setDisallowedPolicyForAccount(admin: Want, feature: string, disallow: boolean, accountId: number): void

Disallows a feature for a specified user.

**Since:** 14

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccount)

In a multi-MDM application scenario, the [Strict Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-1-security-first) rule applies.

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | string | Yes | Feature name. - fingerprint: device fingerprint authentication capability. Currently, it is supported only on PC/2in1 devices. The following rules apply when this parameter is used: 1. If the device fingerprint authentication capability has been disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) API, passing this parameter through this API reports a policy conflict. 2. After the device fingerprint authentication capability of a specified user is disabled/enabled through this API, if the device fingerprint authentication capability is then disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) API, the latter overrides the former policy. If the device fingerprint authentication capability is then enabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) API, all users are allowed to use the device fingerprint authentication capability. - print20+: device printing capability. Before API version 23, it is supported only on PC/2in1 devices. Starting from API version 23, it is supported on PC/2in1, Phone, and Tablet devices. If the device printing capability of a specified user is disabled through this API, and the device printing capability is then enabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) API, the device printing capability of that user remains disabled. - mtpClient20+: MTP client capability (write only). Currently, it is supported only on PC/2in1 devices. MTP (Media Transfer Protocol) allows users to linearly access media files on mobile devices. If the device MTP client capability has been disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) API, disabling the MTP client write capability of a user through this API reports a policy conflict. - usbStorageDeviceWrite20+: USB storage device write capability. Currently, it is supported only on PC/2in1 enterprise devices. In the following four cases, disabling the USB storage device write capability of a user through this API reports a policy conflict. 1) The device USB capability has been disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) API. 2) The USB storage device access policy has been set to read-only/disabled through the [setUsbStorageDeviceAccessPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetusbstoragedeviceaccesspolicy) API. 3) A storage-type USB device has been added to the disallowed list through the [addDisallowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageradddisallowedusbdevices14) API. 4) External storage device mount interception has been enabled through the [setExternalStorageInterceptEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetexternalstorageinterceptenable) API. - diskRecoveryKey20+: [key export](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-export-key-arkts) recovery capability. Currently, it is supported only on PC/2in1 devices. - sudo20+: superuser do, which means executing as a superuser. Currently, it is supported only on PC/2in1 devices. After it is disabled, the enterprise space or personal space cannot execute as a superuser. If the device-level sudo capability has been disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicy24) API, calling this API to disable the user-level sudo capability causes a policy conflict and throws error code 9200010. - distributedTransmissionOutgoing20+: capability of one-way distributed data transmission between devices (only transmitting data to other devices). If the distributed service has been disabled through the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccount) API, disabling the capability of one-way distributed data transmission between devices through this API reports a policy conflict. - openFileBoost23+: [file opening acceleration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api), which provides applications with the capability to perceive the file open acceleration status. By integrating the corresponding APIs, applications can perceive the acceleration status of files, and then implement features such as displaying a unique UI (user interface) indicator for accelerated files, optimizing the user file open experience. Currently, it is supported only on PC/2in1 devices. |
| disallow | boolean | Yes | Whether to disallow the feature. The value **true** means to disallow the feature; the value **false** means the opposite. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200010 | A conflict policy has been configured. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  restrictions.setDisallowedPolicyForAccount(wantTemp, 'fingerprint', true, 100);
  console.info('Succeeded in setting fingerprint disabled');
} catch (err) {
  console.error(`Failed to set fingerprint disabled. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getDisallowedPolicyForAccount(deprecated)

getDisallowedPolicyForAccount(admin: Want | null, feature: string, accountId: number): boolean

Obtains the status of a feature for a specified user.

**Since:** 14

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.getDisallowedPolicyForAccount](#restrictionsgetdisallowedpolicyforaccount)

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) \| null | Yes | Enterprise Device Management Extension. The Want must contain the abilityName of the Enterprise Device Management Extension capability and the bundleName of the application where it resides. Before API version 20, this API is called to obtain the status of a feature for a specified user. When multiple MDM applications exist on a device, pass in admin to query the policy set by the corresponding admin. Starting from API version 20, admin additionally supports passing in null. When null is passed in, the policy that actually takes effect on the entire device is queried. |
| feature | string | Yes | Feature name. - fingerprint: Device Fingerprint Authentication Capability, which is currently supported only on PC/2-in-1 devices. When this parameter is used, the following rules apply: after the Device Fingerprint Authentication Capability of a specified user has been disabled/enabled through [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated), if the Device Fingerprint Authentication Capability is then disabled through [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated), the latter overrides the former. In this case, the result returned by this API is false. - mtpClient20+: MTP client capability (write only), which is currently supported only on PC/2-in-1 devices. MTP (Media Transfer Protocol) allows users to linearly access media files on mobile devices. - usbStorageDeviceWrite20+: USB storage device write capability, which is currently supported only on PC/2-in-1 Enterprise Devices. - diskRecoveryKey20+: recovery [key export](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-export-key-arkts) capability, which is currently supported only on PC/2-in-1 devices. - sudo20+: superuser do, which means executing as a superuser. It is currently supported only on PC/2-in-1 devices. After it is disabled, the Enterprise Space or Personal Space cannot execute as a superuser. - distributedTransmissionOutgoing20+: capability of distributed one-way data transmission between devices (only including transmitting data to other devices), - print20+: Device Printing Capability. Before API version 23, it is supported only on PC/2-in-1 devices. Starting from API version 23, it is supported on PC/2-in-1, Phone, and Tablet devices. If the Device Printing Capability is disabled through [setDisallowedPolicy](#restrictionssetdisallowedpolicydeprecated) and then enabled for a user through [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated), the result returned by this API is that the user has enabled the printing capability, but the actual printing capability has been disabled. - openFileBoost23+: [file opening acceleration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api), which provides applications with the capability to perceive the file open acceleration status. By integrating the corresponding API, an application can perceive the acceleration status of a file, and then provide a unique UI (user interface) identifier for accelerated files to optimize the user file open experience. It is currently supported only on PC/2-in-1 devices. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

**Return value**

| Type | Description |
| --- | --- |
| boolean | The value **true** means the feature is disabled; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  let result: boolean = restrictions.getDisallowedPolicyForAccount(wantTemp, 'fingerprint', 100);
  console.info(`Succeeded in querying is the fingerprint function disabled : ${result}`);
} catch (err) {
  console.error(`Failed to set fingerprint disabled. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.addDisallowedListForAccount14+

addDisallowedListForAccount(admin: Want, feature: string, list: Array<string>, accountId: number): void

Adds a list of applications that are not allowed to use a feature for a specified user.

In multiple MDM application scenarios, follow the [merge](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-4-policy-merging) rule.

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | string | Yes | Feature to set. - **snapshotSkip**: screen snapshot capability. |
| list | Array<string> | Yes | App bundle name list. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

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
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};
// Replace with actual values.
let valueList:Array<string> = ["com.xx.aa.", "com.xx.bb"];
try {
  // Replace parameters with actual values.
  restrictions.addDisallowedListForAccount(wantTemp, 'snapshotSkip', valueList, 100);
  console.info('Succeeded in adding disallowed snapshotSkip feature');
} catch (err) {
  console.error(`Failed to add disallowed snapshotSkip feature. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.removeDisallowedListForAccount14+

removeDisallowedListForAccount(admin: Want, feature: string, list: Array<string>, accountId: number): void

Removes the list of applications that are not allowed to use a feature for a specified user.

In multiple MDM application scenarios, follow the [merge](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-4-policy-merging) rule.

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | string | Yes | Feature to set. - **snapshotSkip**: screen snapshot capability. |
| list | Array<string> | Yes | List of content such as the bundle names. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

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
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};
// Replace with actual values.
let valueList:Array<string> = ["com.xx.aa.", "com.xx.bb"];
try {
  // Replace parameters with actual values.
  restrictions.removeDisallowedListForAccount(wantTemp, 'snapshotSkip', valueList, 100);
  console.info('Succeeded in removing disallowed snapshotSkip feature');
} catch (err) {
  console.error(`Failed to remove disallowed snapshotSkip feature. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getDisallowedListForAccount14+

getDisallowedListForAccount(admin: Want, feature: string, accountId: number): Array<string>

Obtains the list of applications that are not allowed to use a feature for a specified user.

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | string | Yes | Feature to set. - **snapshotSkip**: screen snapshot capability. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

**Return value**

| Type | Description |
| --- | --- |
| Array<string> | List of applications that have been added by the user and for which a certain feature is disabled. |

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
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  let result: Array<string> = restrictions.getDisallowedListForAccount(wantTemp, 'snapshotSkip', 100);
  console.info('Succeeded in querying disallowed list for account');
} catch (err) {
  console.error(`Failed to query disallowed list for account. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.setUserRestriction(deprecated)

setUserRestriction(admin: Want, settingsItem: string, restricted: boolean): void

Sets restrictions on user behaviors.

**Since:** 20

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.setUserRestriction](#restrictionssetuserrestriction)

In a multi-MDM application scenario, the [Strict Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-1-security-first) rule applies.

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | string | Yes | Behavior name. Only the following values are supported. If other values are passed, an error will be reported. - **setApn**: APN configuration, currently supported only on smartphones and tablets. - **powerLongPress**: capability to open the power menu by long-pressing the power button. Currently, only smartphones and tablets are supported. - **setEthernetIp**: Ethernet IP address configuration, currently supported only on PCs/2-in-1 devices. - **setDeviceName**: device name configuration, currently supported only on PCs/2-in-1 devices, smartphones, and tablets. When it is disabled, the device name cannot be modified in the following settings: **About**, **Bluetooth**, and **More connectivity options** > **NearLink** on PCs/2-in-1 devices, and **About**, **Bluetooth**, and **Personal hotspot** on smartphones and tablets. - **setBiometricsAndScreenLock**: screen lock password configuration, currently supported only on PCs/2-in-1 devices, smartphones, and tablets. |
| restricted | boolean | Yes | Whether to disable the action. The value **true** means to disable the action, and **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { Want } from '@kit.AbilityKit';
import { restrictions } from '@kit.MDMKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  restrictions.setUserRestriction(wantTemp, 'setApn', true);
  console.info('Succeeded in restricting from setting apn');
} catch (err) {
  console.error(`Failed to restrict from setting apn. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getUserRestricted(deprecated)

getUserRestricted(admin: Want, settingsItem: string): boolean

Obtains the disabled status of a setting item.

**Since:** 20

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.getUserRestricted](#restrictionsgetuserrestricted)

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | string | Yes | Setting item. - **setEthernetIp**: Ethernet IP address configuration, currently supported only on PCs/2-in-1 devices. - **setDeviceName**: device name configuration, currently supported only on PCs/2-in-1 devices, smartphones, and tablets. When it is disabled, the device name cannot be modified in the following settings: **About**, **Bluetooth**, and **More connectivity options** > **NearLink** on PCs/2-in-1 devices, and **About**, **Bluetooth**, and **Personal hotspot** on smartphones and tablets. - **setBiometricsAndScreenLock**: screen lock password configuration, currently supported only on PCs/2-in-1 devices, smartphones, and tablets. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Disabled status of the specified setting item. The value **true** means the item is disabled; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { Want } from '@kit.AbilityKit';
import { restrictions } from '@kit.MDMKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace input parameters with actual values.
  let result: boolean = restrictions.getUserRestricted(wantTemp, 'setEthernetIp');
  console.info('Succeeded in getting user restricted');
} catch (err) {
  console.error(`Failed to get user restricted. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.setUserRestrictionForAccount(deprecated)

setUserRestrictionForAccount(admin: Want, settingsItem: string, accountId: number, restricted: boolean): void

Sets restrictions on specified user behaviors.

**Since:** 23

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.setUserRestrictionForAccount](#restrictionssetuserrestrictionforaccount)

In a multi-MDM application scenario, the [Strict Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-1-security-first) rule applies.

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | string | Yes | User behavior. - **modifyWallpaper**: Modify the wallpaper, including the lock screen wallpaper and home screen wallpaper.Before configuring this feature, the device must be deployed commercially via HEM. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |
| restricted | boolean | Yes | Whether to disable the action. The value **true** means to disable the action, and **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { Want } from '@kit.AbilityKit';
import { restrictions } from '@kit.MDMKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};
// Replace with actual values.
let userId = 100;
let settingsItem: string = "modifyWallpaper";
try {
  restrictions.setUserRestrictionForAccount(wantTemp, settingsItem, userId, true);
  console.info('Succeeded in restricting from setting modifyWallpaper');
} catch (err) {
  console.error(`Failed to restrict from setting modifyWallpaper. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getUserRestrictedForAccount(deprecated)

getUserRestrictedForAccount(admin: Want | null, settingsItem: string, accountId: number): boolean

Obtains the disabled status of a setting item for a specified user.

**Since:** 23

**Deprecated since:** 26.0.0

**Substitutes:** [restrictions.getUserRestrictedForAccount](#restrictionsgetuserrestrictedforaccount)

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) \| null | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | string | Yes | Specified setting item. - modifyWallpaper: modifies the wallpaper, including the lock screen wallpaper and the home screen wallpaper. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Disabled status of the specified setting item. The value **true** means the item is disabled; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { Want } from '@kit.AbilityKit';
import { restrictions } from '@kit.MDMKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

// Replace with actual values.
let userId = 100;
let settingsItem: string = "modifyWallpaper";
try {
  let result: boolean = restrictions.getUserRestrictedForAccount(wantTemp, settingsItem, userId);
  console.info(`Succeeded in getting user restricted: ${result}`);
} catch (err) {
  console.error(`Failed to get user restricted. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.setDisallowedPolicy24+

setDisallowedPolicy(admin: Want, feature: FeatureForDevice, disallow: boolean): void

Enables or disables a specified device feature. Once disabled, the feature cannot be used.

In a multi-MDM application scenario, the [Strict Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-1-security-first) rule applies.

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | [FeatureForDevice](#featurefordevice24) | Yes | Device feature to be enabled or disabled. **Note:** An application granted with the ohos.permission.PERSONAL_MANAGE_RESTRICTIONS permission and activated as the [BDA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#byod-device-admin-bda) via [startAdminProvision](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagerstartadminprovision15) can use this API to set the [FeatureForDevice.WIFI_P2P](#featurefordevice24) feature. |
| disallow | boolean | Yes | Whether to disallow the feature. The value **true** means to disallow the feature; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200010 | A conflict policy has been configured. |
| 9200013 | The enterprise management policy has been successfully set, but the function has not taken effect in real time. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  restrictions.setDisallowedPolicy(wantTemp, restrictions.FeatureForDevice.WIFI_P2P, true);
  console.info('Succeeded in setting Wi-Fi P2P disabled');
} catch (err) {
  console.error(`Failed to set Wi-Fi P2P disabled. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getDisallowedPolicy24+

getDisallowedPolicy(admin: Want | null, feature: FeatureForDevice): boolean

Queries whether a specified device feature is disabled.

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) \| null | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | [FeatureForDevice](#featurefordevice24) | Yes | Device feature to be queried. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | The value **true** indicates the device feature is disabled, and the value **false** indicates the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  let result: boolean = restrictions.getDisallowedPolicy(wantTemp, restrictions.FeatureForDevice.WIFI_P2P);
  console.info(`Succeeded in querying whether Wi-Fi P2P is disabled. Disabled status: ${result}`);
} catch (err) {
  console.error(`Failed to get Wi-Fi P2P disabled status. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.setDisallowedPolicyForAccount

setDisallowedPolicyForAccount(admin: Want, feature: FeatureForAccount, disallow: boolean, accountId: number): void

Disallows a feature for a specified user.

**Since**: 26.0.0

In a multi-MDM application scenario, the [Strict Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-multi-mdm#rule-1-security-first) rule applies.

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| feature | [FeatureForAccount](#featureforaccount) | Yes | User feature to be disabled or allowed. When the value of feature is SUPER_HUB, if the transfer station has been added to the list of apps that cannot be stopped for the current user through the [addUserNonStopApps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageraddusernonstopapps22) API, calling this API to disable the transfer station causes a policy conflict and throws error code 9200010. You can remove the transfer station from the list of apps that cannot be stopped for the current user through the [removeUserNonStopApps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanagerremoveusernonstopapps22) API to resolve the conflict. When the value of feature is DISTRIBUTED_TRANSMISSION, if the capability of distributed one-way data transmission between devices has been disabled through the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated) API, calling this API to disable the distributed management service causes a policy conflict and throws error code 9200010. You can cancel the disabling of distributed one-way data transmission between devices through the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccountdeprecated) API to resolve the conflict. When the value of feature is SUDO, if the device-level sudo capability has been disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicy24) API, calling this API to disable the user-level sudo capability causes a policy conflict and throws error code 9200010. |
| disallow | boolean | Yes | Whether to disallow the feature. The value **true** means to disallow the feature; the value **false** means the opposite. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). When **feature** is set to **SUPER_HUB**, this parameter can only be set to the ID of the current user. Otherwise, error code 9200012 will be reported. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200010 | A conflict policy has been configured. |
| 9200012 | Parameter verification failed. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  restrictions.setDisallowedPolicyForAccount(wantTemp, restrictions.FeatureForAccount.SUPER_HUB, true, 100);
  console.info('Succeeded in setting super hub disabled');
} catch (err) {
  console.error(`Failed to set super hub disabled. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getDisallowedPolicyForAccount

getDisallowedPolicyForAccount(admin: Want | null, feature: FeatureForAccount, accountId: number): boolean

Obtains the status of a feature for a specified user.

**Since**: 26.0.0

**Required permissions**: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) \| null | Yes | Enterprise Device Management Extension component. The Want must contain the abilityName of the Enterprise Device Management Extension capability and the bundleName of the application where it resides. When multiple MDM applications exist on the device, pass admin to query the policy set by the corresponding admin. Pass null to query the policy that actually takes effect on the entire device. |
| feature | [FeatureForAccount](#featureforaccount) | Yes | User feature to be queried. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

**Return value**

| Type | Description |
| --- | --- |
| boolean | The value **true** means the feature is disabled; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200012 | Parameter verification failed. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  let result: boolean = restrictions.getDisallowedPolicyForAccount(wantTemp,
    restrictions.FeatureForAccount.SUPER_HUB, 100);
  console.info(`Succeeded in querying whether the super hub is disabled: ${result}`);
} catch (err) {
  console.error(`Failed to get whether super hub is disabled. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.setUserRestriction

setUserRestriction(admin: Want, settingsItem: SettingsForDevice, restricted: boolean): void

Restricts users from modifying specified device setting items.

**Since**: 26.0.0

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | [SettingsForDevice](#settingsfordevice) | Yes | Device setting items to be restricted from modification. |
| restricted | boolean | Yes | The value **true** means to disable the action, and **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  restrictions.setUserRestriction(wantTemp, restrictions.SettingsForDevice.SET_APN, true);
  console.info('Succeeded in restricting from setting apn');
} catch (err) {
  console.error(`Failed to restrict from setting apn. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getUserRestricted

getUserRestricted(admin: Want, settingsItem: SettingsForDevice): boolean

Obtains the disabled status of the specified device setting item.

**Since**: 26.0.0

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | [SettingsForDevice](#settingsfordevice) | Yes | Device setting item to be queried. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Disabled status of the specified device setting item. The value **true** means the item is disabled; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  let result: boolean = restrictions.getUserRestricted(wantTemp, restrictions.SettingsForDevice.SET_APN);
  console.info(`Succeeded in getting user restricted: ${result}`);
} catch (err) {
  console.error(`Failed to get user restricted. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.setUserRestrictionForAccount

setUserRestrictionForAccount(admin: Want, settingsItem: SettingsForAccount, accountId: number, restricted: boolean): void

Restricts a specified user from modifying specified setting items.

**Since**: 26.0.0

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | [SettingsForAccount](#settingsforaccount) | Yes | User setting items to be restricted from modification. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |
| restricted | boolean | Yes | The value **true** means to disable the action, and **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200012 | Parameter verification failed. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  restrictions.setUserRestrictionForAccount(wantTemp, restrictions.SettingsForAccount.MODIFY_WALLPAPER, 100, true);
  console.info('Succeeded in restricting from setting modifyWallpaper');
} catch (err) {
  console.error(`Failed to restrict from setting modifyWallpaper. Code is ${err.code}, message is ${err.message}`);
}
```

#### restrictions.getUserRestrictedForAccount

getUserRestrictedForAccount(admin: Want | null, settingsItem: SettingsForAccount, accountId: number): boolean

Obtains the disabled status of a setting item for a specified user.

**Since**: 26.0.0

**Required permissions**: ohos.permission.ENTERPRISE_SET_USER_RESTRICTION

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) \| null | Yes | EnterpriseAdminExtensionAbility. **Want** must contain the ability name of the EnterpriseAdminExtensionAbility and the bundle name of the application. |
| settingsItem | [SettingsForAccount](#settingsforaccount) | Yes | User setting item to be queried. |
| accountId | number | Yes | User ID, which must be greater than or equal to 0. **accountId** can be obtained via APIs such as [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9-1). |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Disabled status of the specified user setting item. The value **true** means the item is disabled; the value **false** means the opposite. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200002 | The administrator application does not have permission to manage the device. |
| 9200012 | Parameter verification failed. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

```
import { restrictions } from '@kit.MDMKit';
import { Want } from '@kit.AbilityKit';

let wantTemp: Want = {
  // Replace with actual values.
  bundleName: 'com.example.myapplication',
  abilityName: 'EnterpriseAdminAbility'
};

try {
  // Replace parameters with actual values.
  let result: boolean = restrictions.getUserRestrictedForAccount(wantTemp, restrictions.SettingsForAccount.MODIFY_WALLPAPER, 100);
  console.info(`Succeeded in getting user restricted: ${result}`);
} catch (err) {
  console.error(`Failed to get user restricted. Code is ${err.code}, message is ${err.message}`);
}
```

#### FeatureForDevice24+

Enumerates device features.

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| WIFI_P2P | 0 | Wi-Fi P2P (peer-to-peer connection), which allows devices to directly connect to each other without an access point. Once this feature is disallowed, devices cannot be connected through Wi-Fi P2P, affecting application functions that require direct Wi-Fi connections, such as file transfer, online gaming, and screen sharing. |
| X_KEY | 1 | X key capability. After it is disabled, the X key cannot be used to directly access applications or services (for example, opening the camera, flashlight, or calculator). **Since:** 26.0.1 |
| LOCAL_INPUT | 2 | After local input (including the keyboard, mouse, touchpad, and touchscreen) is disabled, operations cannot be performed through local input. You can restart the device to cancel the disabling. If local input is disabled when the screen is off, the screen cannot be woken up. If the screen automatically turns off after this feature is disabled, the screen also cannot be woken up. **Since**: 26.0.0 |
| PACKET_FILTERING | 3 | Network packet filtering control policy, which determines whether to allow or discard network data packets based on preset rules. For details, see [net_trafficfilter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h). After it is disabled, packet filtering rules added through the [OH_TrafficFilter_AddPacketRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addpacketrule) API can still be added successfully, but they no longer take effect. They can be used again after the disabling is canceled. Currently, this capability is supported only on PC/2-in-1 devices. **Since:** 26.0.1 |
| SUDO | 4 | Device-level SUDO control policy. Currently, this capability is supported only on PC/2-in-1 devices. After it is disabled, the sudo command cannot be used. If the sudo capability of a user has been disabled through [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccount), enabling the sudo capability again will report a policy conflict. **Since:** 26.0.1 |
| TRAFFIC_REDIRECTION | 5 | Network traffic redirection control policy, which forwards matching TCP traffic to other ports based on preset rules. For details, see [net_trafficfilter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h). After it is disabled, redirection rules added through the [OH_TrafficFilter_AddRedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addredirectrule) API can still be added successfully, but they no longer take effect. They can be used again after the disabling is canceled. Currently, this capability is supported only on PC/2-in-1 devices. **Since:** 26.0.0 |
| CORE_DUMP | 6 | Create a file dump. After this capability is disabled, file dumps cannot be created through the task manager. Currently, this capability is supported only on PCs/2-in-1 devices. **Since**: 26.0.0 |
| RS232 | 7 | RS-232 serial port control policy. If this capability is disabled, data cannot be transmitted via the RS-232 serial port. Currently, this capability is supported only on PCs/2-in-1 devices. (some devices do not support the RS-232 serial port). **Since**: 26.0.0 |
| DISK_ERASURE | 8 | Disk erasure capability. Once disabled, the "Disk Erasure" entry will be grayed out. Currently, this capability is supported only on PCs/2-in-1 devices. **Since**: 26.0.0 |
| BLUETOOTH | 9 | Device Bluetooth capability. If a Bluetooth device blocklist or trustlist is configured via [addDisallowedBluetoothDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-bluetoothmanager#bluetoothmanageradddisallowedbluetoothdevices20) or [addAllowedBluetoothDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-bluetoothmanager#bluetoothmanageraddallowedbluetoothdevices), disabling Bluetooth via this API takes priority. The blocklist or trustlist will only take effect after Bluetooth is re-enabled. **Since**: 26.0.0 |
| MODIFY_DATE_TIME | 10 | Device capability to modify system time. **Since**: 26.0.0 |
| PRINTER | 11 | Device printing capability. When the device printing capability has been disabled, enabling printing for a specific user via the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccount) API will not take effect. The printing capability remains disabled for that user. **Since**: 26.0.0 |
| HDC | 12 | Capability for other devices to connect to and debug this device via HDC. Disabling this capability prevents external devices from connecting or debugging via HDC. **Since**: 26.0.0 |
| MICROPHONE | 13 | Device microphone capability. **Since**: 26.0.0 |
| FINGERPRINT | 14 | Device fingerprint authentication capability. Enable device fingerprint authentication will trigger a policy conflict if fingerprint authentication has already been disabled for a user via [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccount). **Since**: 26.0.0 |
| USB | 15 | Device USB capability. After it is disabled, external USB devices cannot be used, that is, when the current device is in HOST mode, other DEVICE devices cannot be connected externally. In the following six cases, disabling the device USB capability again will report a policy conflict. 1) A USB device allowlist has been added through the [addAllowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageraddallowedusbdevices) API. 2) The USB storage device access policy has been set to read-only or disabled through the [setUsbStorageDeviceAccessPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetusbstoragedeviceaccesspolicy) API. 3) A prohibited USB device type has been added through the [addDisallowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageradddisallowedusbdevices14) API. 4) The USB storage device write capability of a user has been disabled through the [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccount) API. 5) USB-to-serial is disabled ([USB_SERIAL](#featurefordevice24)). 6) External storage device mount interception has been enabled through the [setExternalStorageInterceptEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetexternalstorageinterceptenable) API. **Since:** 26.0.0 |
| WIFI | 16 | Device Wi-Fi capability. **Since**: 26.0.0 |
| TETHERING | 17 | Network tethering capability (the ability to share the device's internet connection with other devices, that is, hotspot sharing). **Since**: 26.0.0 |
| INACTIVE_USER_FREEZE | 18 | Capability of freezing inactive users. When this capability is disabled, non-**UIAbility** processes will generally not be frozen, and background tasks requested by **UIAbility** (such as transient tasks, continuous tasks, deferred tasks, or energy efficiency resources) will also not be frozen. Currently, this capability is supported only on PCs/2-in-1 devices. When the system switches to the enterprise space user, the personal space users are inactive users. **Since**: 26.0.0 |
| CAMERA | 19 | Device camera capability. **Since**: 26.0.0 |
| MTP_CLIENT | 20 | MTP client capability (including reading and writing). Currently, this feature is supported only on PC/2-in-1 devices. Before configuring this feature, the device must be deployed commercially via HEM.MTP (Media Transfer Protocol) allows users to linearly access media files on mobile devices. When the MTP client write capability of a user has been disabled through [setDisallowedPolicyForAccount](#restrictionssetdisallowedpolicyforaccount), disabling the MTP client capability again will report a policy conflict. **Since:** 26.0.0 |
| MTP_SERVER | 21 | MTP server capability, currently supported only on phone and tablets. **Since**: 26.0.0 |
| SAMBA_CLIENT | 22 | Samba client capability, currently supported only on PC/2-in-1 devices. Samba is a free software that implements the SMB protocol on Linux and UNIX systems, consisting of both server and client programs. Server Message Block (SMB) is a communication protocol for sharing files and printers over the local area network (LAN). It provides resource-sharing services, such as files and printers, among different computers within the LAN. As a client/server protocol, SMB allows clients to access shared resources hosted on servers. **Since**: 26.0.0 |
| SAMBA_SERVER | 23 | Samba server capability, currently supported only on PC/2-in-1 devices. **Since**: 26.0.0 |
| BACKUP_AND_RESTORE | 24 | Backup and restore capability. If this feature is disabled, the **Settings** > **System** > **Backup & Restore** and **Settings** > **Cloud** options will be dimmed. Currently, this feature is supported only on phones and tablets. To completely disable the backup and restore capability, you are advised to call [applicationManager.addDisallowedRunningBundlesSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageradddisallowedrunningbundlessync) to disable applications with this feature, such as Backup & Restore, HiSuite, and Cloud. **Since**: 26.0.0 |
| MAINTENANCE_MODE | 25 | Device maintenance mode capability. **Since**: 26.0.0 |
| MMS | 26 | Multimedia Messaging Service (MMS) capability to receive and send multimedia messages. Currently, this feature is supported only on smartphones and tablets. **Since**: 26.0.0 |
| SMS | 27 | Short Messaging Service (SMS) capability to receive and send SMS messages. Currently, this feature is supported only on smartphones and tablets. **Since**: 26.0.0 |
| MOBILE_DATA | 28 | Cellular data capability, which is supported only on smartphones and tablets. **Since**: 26.0.0 |
| AIRPLANE_MODE | 29 | Airplane mode capability, which is supported only on smartphones and tablets. **Since**: 26.0.0 |
| VPN | 30 | Virtual Private Network (VPN) capability. **Since**: 26.0.0 |
| NOTIFICATION | 31 | Device notification capability. After this capability is disabled, notifications sent by system applications and third-party applications will not be displayed. However, notification capabilities for system services are not affected. If you disable the device-level notification capability after an allowed notification bundle has already been set via [addAllowedNotificationBundles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageraddallowednotificationbundles), error code 9200010 will be reported. **Since**: 26.0.0 |
| NFC | 32 | Near Field Communication (NFC) capability, which is supported only on phones and tablets. **Since**: 26.0.0 |
| PRIVATE_SPACE | 33 | Privacy space creation capability, which is supported only on smartphones and tablets. This setting does not affect existing private spaces. **Since**: 26.0.0 |
| TELEPHONE_CALL | 34 | Call capability. Disabling this feature blocks incoming or outgoing calls. Currently, this feature is supported only on smartphones and tablets. **Since**: 26.0.0 |
| APP_CLONE | 35 | [Application clone capability](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone). When this feature is disabled, new application clones cannot be created. This feature is invalid for the application clone that has been created. **Since**: 26.0.0 |
| EXTERNAL_STORAGE_CARD | 36 | External storage capability. Disabling this feature prohibits the use of external storage and unmounts currently connected external storage. If files are in use during unmounting, unmounting may fail with error code 9200013. After external storage is disabled and then enabled again, you need to manually reconnect the external storage. **Since**: 26.0.0 |
| RANDOM_MAC | 37 | Random MAC address capability for Wi-Fi connections. When this feature is disabled, only the device's physical MAC address can be used for Wi-Fi connections. **Since**: 26.0.0 |
| UNMUTE_DEVICE | 38 | Device audio playback capability. When this feature is disabled, media playback will be muted, while [cellular calls](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-call-overview) remain unaffected. **Since**: 26.0.0 |
| HDC_REMOTE | 39 | Capability of the device to debug other devices through HDC. Currently, this feature can be set only for PCs/2-in-1 devices. Disabling this capability prevents debugging smartphones, tablets, PCs, smart watches, and other devices via HDC. **Since**: 26.0.0 |
| VIRTUAL_SERVICE | 40 | Device virtualization service capability, which refers to the system capability of running other operating system platforms (such as Linux and Windows) through virtualization technology by leveraging the redundancy of the device's hardware resources. If this capability is disabled, it is advised to uninstall all applications related to the virtualization service and prohibit their reinstallation. **Since**: 26.0.0 |
| USB_SERIAL | 41 | Device USB-to-serial port capability. After the capability is disabled, external USB-to-serial port devices will be unavailable. Disabling the USB-to-Serial capability in any of the following scenario will trigger a policy conflict: 1. A list of allowed USB devices has been configured via the [addAllowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageraddallowedusbdevices) API. 2. The device ([USB](#featurefordevice24)) capability has been disabled. **Since**: 26.0.0 |
| SCREEN_SHOT | 42 | Screenshot capability. After this capability is disabled, screenshots cannot be taken. **Since**: 26.0.0 |
| SCREEN_RECORD | 43 | Screen recording capability. After this capability is disabled, screen recording cannot be performed. **Since**: 26.0.0 |
| DISK_RECOVERY_KEY | 44 | [Key export](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-export-key-arkts) recovery capability. Currently, it is supported only on PCs/2-in-1 devices. **Since**: 26.0.0 |
| NEAR_LINK | 45 | NearLink capability. **Since**: 26.0.0 |
| DEVELOPER_MODE | 46 | Developer mode. Disabling this feature takes effect after the device is restarted. **Since**: 26.0.0 |
| RESET_FACTORY | 47 | Factory reset capability. **Since**: 26.0.0 |
| REMOTE_DESK | 48 | Remote desktop capability. **Since**: 26.0.0 |
| REMOTE_DIAGNOSIS | 49 | Remote diagnosis capability. **Since**: 26.0.0 |
| OTA_UPDATE | 50 | Public network system upgrade capability. **Since**: 26.0.0 |
| SYSTEM_ROLLBACK | 51 | System rollback capability. After it is disabled, the system version cannot be rolled back. Currently, this capability is supported only on phones and tablets. **Since:** 26.0.1 |
| SATA_ODD_BURN | 52 | Built-in optical drive burning capability. After it is disabled, burning cannot be performed through the built-in optical drive. Currently, this capability is supported only on PC/2-in-1 devices. On other devices, calling the setting API returns error code 801, and calling the query API returns the default value. **Since:** 26.0.1 |
| SUPER_PRIVACY | 53 | Super privacy mode. After it is disabled, the super privacy mode cannot be enabled. Currently, this capability is supported only on phones and tablets. **Since:** 26.0.1 |

#### FeatureForAccount

Enumerates the features that can be disabled or enabled for a specified user.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

| Name | Value | Description |
| --- | --- | --- |
| MULTI_WINDOW | 0 | System multi-window. Currently, this feature is available only on phones and tablets. Once disabled, the system multi-window feature (split-screen, one-click split-screen, Multi-Window, and floating window) cannot be used. If the feature is currently active, the current usage remains unaffected. However, it cannot be used once closed. |
| DISTRIBUTED_TRANSMISSION | 1 | [Distributed management service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributedservice-kit-intro#working-principles). Once disabled, functions such as discovery, authentication, query, and listening in the distributed device management service cannot be used. |
| SUPER_HUB | 2 | SuperHub. Currently, this feature is available only on phones and tablets. Once disabled, the SuperHub feature cannot be used. If SuperHub is currently active, the current usage remains unaffected. However, it cannot be used once closed. |
| FINGERPRINT | 3 | Device fingerprint authentication capability. Currently, this feature is supported only on PCs/2-in-1 devices. The rules for using this capability are as follows: 1. After the device fingerprint authentication capability ([FeatureForDevice.FINGERPRINT](#featurefordevice24)) is disabled, disabling this capability for a specific user will result in a policy conflict. 2. After the device fingerprint authentication capability is disabled or enabled for a specific user, disabling this capability ([FeatureForDevice.FINGERPRINT](#featurefordevice24)) globally will override the user-specific policy. Subsequently, re-enabling this capability ([FeatureForDevice.FINGERPRINT](#featurefordevice24)) globally will allow all users to use device fingerprint authentication. |
| PRINT | 4 | Device printing capability. If the device printing capability is disabled for a specific user, it remains disabled for that user even if the device printing capability ([FeatureForDevice.PRINTER](#featurefordevice24)) capability is enabled globally. |
| MTP_CLIENT | 5 | MTP client capability (write only), currently supported only on PC/2-in-1 devices. MTP (Media Transfer Protocol) allows users to linearly access media files on mobile devices. Taking a phone as an example, for file operations, the phone can be dragged to a computer, but the computer cannot be dragged to the phone. When the device MTP client capability ([FeatureForDevice.MTP_CLIENT](#featurefordevice24)) is already disabled, disabling the MTP client write capability of a specific user reports a policy conflict. |
| USB_STORAGE_DEVICE_WRITE | 6 | USB storage device write capability. Currently, it is supported only on PC/2-in-1 enterprise devices. In the following four cases, disabling the USB storage device write capability of a user reports a policy conflict. 1) The device USB capability has been disabled ([FeatureForDevice.USB](#featurefordevice24)). 2) The USB storage device access policy has been set to read-only or disabled through the [setUsbStorageDeviceAccessPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetusbstoragedeviceaccesspolicy) API. 3) A storage-type USB device has been added to the disallowed list through the [addDisallowedUsbDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanageradddisallowedusbdevices14) API. 4) The mounting interception of external storage devices has been enabled through the [setExternalStorageInterceptEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-usbmanager#usbmanagersetexternalstorageinterceptenable) API. |
| DISK_RECOVERY_KEY | 7 | [Key export](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-export-key-arkts) recovery capability. Currently, it is supported only on PCs/2-in-1 devices. |
| SUDO | 8 | superuser do, which means executing as a superuser. Currently, it is supported only on PC/2-in-1 devices. After it is disabled, the enterprise space or personal space cannot execute as a superuser. If the device-level sudo capability has been disabled through the [setDisallowedPolicy](#restrictionssetdisallowedpolicy24) API, calling this API to disable the user-level sudo capability causes a policy conflict and throws error code 9200010. |
| DISTRIBUTED_TRANSMISSION_OUTGOING | 9 | Distributed one-way data transmission between devices (only data transmission to other devices is supported). Disabling distributed one-way data transmission capability between devices after the distributed management service ([DISTRIBUTED_TRANSMISSION](#featureforaccount)) has been disabled will result in a policy conflict. |
| OPEN_FILE_BOOST | 10 | [file opening acceleration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api), providing applications with the ability to sense the file open acceleration status. By integrating the corresponding APIs, apps can detect the acceleration status of files, and further implement features such as displaying unique UI identifiers for accelerated files, thereby optimizing user experience of file opening. Currently, this feature is supported only on PCs/2-in-1 devices. |

#### SettingsForDevice

Enumerates device setting items.

**Since**: 26.0.0

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| SET_APN | 0 | APN configuration, currently supported only on phones and tablets. |
| POWER_LONG_PRESS | 1 | Opens the power menu by long-pressing the power button. Currently, this item is supported only on phones and tablets. |
| SET_ETHERNET_IP | 2 | Changes the Ethernet IP address. Currently, this item is supported only on PCs/2-in-1 devices. |
| SET_DEVICE_NAME | 3 | Changes the device name configuration. Currently, this item is supported only on PCs/2-in-1 devices, phones, and tablets. When it is disabled, the device name cannot be modified in the following settings: **About**, **Bluetooth**, and **More connectivity options** > **NearLink** on PCs/2-in-1 devices, and **About**, **Bluetooth**, and **Personal hotspot** on smartphones and tablets. |
| SET_BIOMETRICS_AND_SCREEN_LOCK | 4 | Changes the screen lock password. Currently, this item is supported only on PCs/2-in-1 devices, phones, and tablets. |

#### SettingsForAccount

Enumerates user setting items.

**Since**: 26.0.0

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| MODIFY_WALLPAPER | 0 | Modifies the wallpaper, including the lock screen wallpaper and the home screen wallpaper.Before configuring this feature, the device must be deployed commercially via HEM. |
