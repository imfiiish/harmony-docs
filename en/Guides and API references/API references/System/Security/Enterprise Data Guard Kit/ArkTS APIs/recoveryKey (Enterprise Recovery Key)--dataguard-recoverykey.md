---
title: "recoveryKey (Enterprise Recovery Key)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey
fileName: dataguard-recoverykey
lang: en
section: "Guides and API references > API references > System > Security > Enterprise Data Guard Kit > ArkTS APIs"
updated: "2026-12-02 12:01:02"
---
# recoveryKey (Enterprise Recovery Key)

This module provides a mechanism for secure decryption of encrypted disk data and an enterprise recovery key for resetting the lock screen password, while ensuring security of user data.

This service is available only to MDM apps for enterprise security control that have been granted the required permissions.

**Since:** 5.0.3(15)

#### Modules to Import

```
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';
```

#### EnterpriseRecoveryKeyInfo

Defines the enterprise recovery key and related encryption parameters.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 5.0.3(15)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enterpriseRecoveryKey | Uint8Array | No | No | Enterprise recovery key encrypted using AES-GCM-256. |
| exportPublicKey | Uint8Array | No | No | Temporary public key used for AES-GCM-256 encryption. |
| iv | Uint8Array | No | No | IV used for AES-GCM-256 encryption. |
| tag | Uint8Array | No | No | Tag used for AES-GCM-256 encryption. |

#### DataVolumeEnterpriseRecoveryKeyInfo

Defines the information of the enterprise recovery key for data disk decryption.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| keyInfo | [EnterpriseRecoveryKeyInfo](#enterpriserecoverykeyinfo) | No | No | Enterprise recovery key data. |
| uuid | string | No | No | Data disk identifier information. |

#### recoveryKey.getEnterpriseRecoveryKey

getEnterpriseRecoveryKey(userId: number): Promise<EnterpriseRecoveryKeyInfo>

Obtains an enterprise recovery key. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userId | number | Yes | ID of the user for whom an enterprise recovery key needs to be obtained. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[EnterpriseRecoveryKeyInfo](#enterpriserecoverykeyinfo)> | Promise used to return the enterprise recovery key and related encryption parameters. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1014400001 | System service error. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |
| 1014400202 | Invalid userId. |
| 1014400203 | The enterprise recovery key already exists. |

**Example:**

```
import { buffer } from '@kit.ArkTS';
import { BusinessError, osAccount } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

async function getEnterpriseRecoveryKey() {
  try {
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let userId: number = await accountManager.getOsAccountLocalId();
    recoveryKey.getEnterpriseRecoveryKey(userId).then((info: recoveryKey.EnterpriseRecoveryKeyInfo) => {
      console.info(`Succeeded in getting enterprise recovery key.`);
      console.info(`EnterpriseRecoveryKeyInfo enterpriseRecoveryKey: ${buffer.from(info.enterpriseRecoveryKey)
        .toString('hex')}`);
      console.info(`EnterpriseRecoveryKeyInfo exportPublicKey: ${buffer.from(info.exportPublicKey).toString('hex')}`);
      console.info(`EnterpriseRecoveryKeyInfo iv: ${buffer.from(info.iv).toString('hex')}`);
      console.info(`EnterpriseRecoveryKeyInfo tag: ${buffer.from(info.tag).toString('hex')}`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to get enterprise recovery key. Code: ${error.code}, message: ${error.message}`);
    });
  } catch (e) {
    console.error(`Failed to testGetEnterpriseRecoveryKey. Code: ${e.code}, message: ${e.message}`);
  }
}
```

#### recoveryKey.getDataVolumeEnterpriseRecoveryKey

getDataVolumeEnterpriseRecoveryKey(path?: string): Promise<Array<DataVolumeEnterpriseRecoveryKeyInfo>>

Obtains the enterprise recovery key for data disk decryption. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | No | Mount path of the data disk. The value length range is (0, 4096). The default value is **undefined**, indicating the keys of all data disks. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<Array<[DataVolumeEnterpriseRecoveryKeyInfo](#datavolumeenterpriserecoverykeyinfo)>> | Promise used to return the list of enterprise recovery keys for data disk decryption. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1014400001 | System service error. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |
| 1014402001 | Invalid data volume. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

// Obtain the enterprise recovery keys of all data disks.
recoveryKey.getDataVolumeEnterpriseRecoveryKey().then((infoList: recoveryKey.DataVolumeEnterpriseRecoveryKeyInfo[]) => {
  console.info(`Succeeded in getting data volume enterprise recovery key. count: ${infoList.length}`);
  for (let i = 0; i < infoList.length; i++) {
    console.info(`DataVolume[${i}] uuid: ${infoList[i].uuid}`);
  }
}).catch((error: BusinessError) => {
  console.error(`Failed to get data volume enterprise recovery key. Code: ${error.code}, message: ${error.message}`);
});
```

#### recoveryKey.getAuthChallenge

getAuthChallenge(): Promise<Uint8Array>

Obtains a challenge before initiating the process of updating the enterprise public key certificate or deleting enterprise recovery key data. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 5.0.3(15)

**Returns**

| Type | Description |
| --- | --- |
| Promise<Uint8Array> | Promise used to return the challenge for updating the enterprise public key certificate or deleting enterprise recovery key data. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1014400001 | System service error. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |

**Example:**

```
import { buffer } from '@kit.ArkTS';
import { BusinessError } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

recoveryKey.getAuthChallenge().then((challenge: Uint8Array) => {
  console.info(`Succeeded in getting challenge. challenge is: ${buffer.from(challenge).toString('hex')}`);
}).catch((error: BusinessError) => {
  console.error(`Failed to get challenge. Code: ${error.code}, message: ${error.message}`);
});
```

#### recoveryKey.updateEnterpriseCertificate

updateEnterpriseCertificate(signature: Uint8Array, cert: Uint8Array): Promise<number>

Updates the enterprise public key certificate. Before this, you need to call the [getAuthChallenge](#recoverykeygetauthchallenge) API to obtain a challenge and [sign it](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-signature). This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| signature | Uint8Array | Yes | [Signature](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-signature) of the challenge. |
| cert | Uint8Array | Yes | Public key certificate in PEM format, which needs to be passed in binary format. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the result. If **0** is returned, the enterprise public key certificate is updated successfully. If no value is returned, the update fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1014400001 | System service error. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |
| 1014400204 | Invalid signature. |
| 1014400205 | Invalid certificate. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

// Replace signature with the real signature generated using the enterprise's public key, private key, and challenge.
let signature: Uint8Array = new Uint8Array([0]);
// Replace cert with the real enterprise certificate data.
let cert: Uint8Array = new Uint8Array([0]);
recoveryKey.updateEnterpriseCertificate(signature, cert).then((ret: number) => {
  console.info(`Succeeded in updating certificate. result is: ${ret}`);
}).catch((error: BusinessError) => {
  console.error(`Failed to update certificate. Code: ${error.code}, message: ${error.message}`);
});
```

#### recoveryKey.deleteEnterpriseRecoveryKey

deleteEnterpriseRecoveryKey(userId: number, signature: Uint8Array): Promise<number>

Deletes data related to the enterprise recovery key. Before this, you need to call the [getAuthChallenge](#recoverykeygetauthchallenge) API to obtain a challenge and [sign it](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-signature). This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userId | number | Yes | ID of the user for whom an enterprise recovery key needs to be deleted. |
| signature | Uint8Array | Yes | [Signature](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-signature) of the challenge. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the result. If **0** is returned, the enterprise recovery key is deleted successfully. If no value is returned, the deletion fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1014400001 | System service error. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |
| 1014400202 | Invalid userId. |
| 1014400204 | Invalid signature. |

**Example:**

```
import { BusinessError, osAccount } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

async function deleteEnterpriseRecoveryKey() {
  try {
    // Replace signature with the real signature generated using the enterprise's public key, private key, and challenge.
    let signature: Uint8Array = new Uint8Array([0]);
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let userId: number = await accountManager.getOsAccountLocalId();
    recoveryKey.deleteEnterpriseRecoveryKey(userId, signature).then((ret: number)=>{
      console.info(`Succeeded in deleting enterprise recovery key. result is: ${ret}`);
    }).catch((error: BusinessError)=>{
      console.error(`Failed to delete enterprise recovery key. Code: ${error.code}, message: ${error.message}`);
    });
  } catch (e) {
    console.error(`Failed to deleteEnterpriseRecoveryKey. Code: ${e.code}, message: ${e.message}`);
  }
}
```

#### recoveryKey.verifyUserIdentityEnterprise

verifyUserIdentityEnterprise(userId: number, userType: number, pinCode: string): Promise<void>

Verifies the identity of an enterprise user. Before exporting the enterprise recovery key to reset the lock screen password, verify the existing lock screen password first. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userId | number | Yes | ID of the user for whom an enterprise recovery key needs to be exported. |
| userType | number | Yes | [User type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#osaccounttype). You can call [getOsAccountType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccounttype9) to obtain the user type. |
| pinCode | string | Yes | Lock screen password, which contains a maximum of 64 characters. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1014400001 | System service error. |
| 1014400103 | Identity authentication failed. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |
| 1014400202 | Invalid userId. |

**Example:**

```
import { BusinessError, osAccount } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

/**
 * @param pinCode Lock screen password entered by the user.
 */
async function verifyUserIdentityEnterprise(pinCode: string) {
  try {
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let accountType: osAccount.OsAccountType = await accountManager.getOsAccountType();

    let userId: number = await accountManager.getOsAccountLocalId();
    let userType: number = accountType.valueOf();
    recoveryKey.verifyUserIdentityEnterprise(userId, userType, pinCode).then(() => {
      console.info(`Succeeded in verifying user identity.`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to verify user identity. Code: ${error.code}, message: ${error.message}`);
    })
  } catch (e) {
    console.error(`Failed to verifyUserIdentityEnterprise. Code: ${e.code}, message: ${e.message}`);
  }
}
```

#### recoveryKey.verifyUserByDialog

verifyUserByDialog(userId: number): Promise<void>

Verifies the identity of an enterprise user through a pop-up. You need to call this API before exporting the enterprise recovery key to reset the lock screen password. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userId | number | Yes | ID of the user for whom an enterprise recovery key needs to be exported. The value must be a positive integer. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1014400001 | System service error. |
| 1014400006 | The user canceled the identity verification process. |
| 1014400102 | User identity authentication timed out. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |
| 1014400202 | Invalid userId. |

**Example:**

```
import { osAccount, BusinessError } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

async function getEnterpriseRecoveryKeyForPinByDialog() {
  try {
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let userId: number = await accountManager.getOsAccountLocalId();
    recoveryKey.verifyUserByDialog(userId).then(() => {
      console.info(`Succeeded in verifying user identity by dialog.`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to verify user identity by dialog. Code: ${error.code}, message: ${error.message}`);
    })
  } catch (e) {
    console.error(`Failed to getEnterpriseRecoveryKeyForPinByDialog. Code: ${e.code}, message: ${e.message}`);
  }
}
```

#### recoveryKey.verifyUserByEnterpriseAuthentication

verifyUserByEnterpriseAuthentication(userId: number, inputData: string): Promise<void>

Verifies the user identity through an enterprise account. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userId | number | Yes | ID of the user for whom a recovery key needs to be exported. The value must be a positive integer. |
| inputData | string | Yes | Password of the enterprise account. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1014400001 | System service error. |
| 1014400103 | Identity authentication failed. |
| 1014400202 | Invalid userId. |
| 1014400207 | Failed to authenticate the enterprise identity. |

**Example:**

```
import { BusinessError, osAccount } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

async function verifyUserByEnterpriseAuthentication() {
  try {
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    // User ID corresponding to the enterprise account.
    let userId: number = await accountManager.getOsAccountLocalId();
    // Replace inputData with the password of the enterprise account.
    let inputData: string = '';
    recoveryKey.verifyUserByEnterpriseAuthentication(userId, inputData).then(() => {
      console.info(`Succeeded in verifying user by enterprise authentication.`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to verify user by enterprise authentication. Code: ${error.code}, message: ${error.message}`);
    });
  } catch (e) {
    console.error(`Failed to verifyUserByEnterpriseAuthentication. Code: ${e.code}, message: ${e.message}`);
  }
}
```

#### recoveryKey.getEnterpriseRecoveryKeyForResettingPin

getEnterpriseRecoveryKeyForResettingPin(userId: number, userType: number): Promise<EnterpriseRecoveryKeyInfo>

Exports the enterprise recovery key used to reset the lock screen password. You need to call the [verifyUserIdentityEnterprise](#recoverykeyverifyuseridentityenterprise), [verifyUserByDialog](#recoverykeyverifyuserbydialog), or [verifyUserByEnterpriseAuthentication](#recoverykeyverifyuserbyenterpriseauthentication) API first to verify the user identity and then call this API within 30 seconds. If this API is called after the timeout interval, [1014400001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard#section1014400001-system-service-error) is returned. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ENTERPRISE_RECOVERY_KEY

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userId | number | Yes | ID of the user for whom an enterprise recovery key needs to be exported. |
| userType | number | Yes | [User type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#osaccounttype). You can call [getOsAccountType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccounttype9) to obtain the user type. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[EnterpriseRecoveryKeyInfo](#enterpriserecoverykeyinfo)> | Promise used to return the enterprise recovery key and related encryption parameters. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1014400001 | System service error. |
| 1014400201 | Invalid device type. The current device is not an enterprise device. |
| 1014400202 | Invalid userId. |

**Example:**

```
import { buffer } from '@kit.ArkTS';
import { BusinessError, osAccount } from '@kit.BasicServicesKit';
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

async function getEnterpriseRecoveryKeyForResettingPin() {
  try {
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let accountType: osAccount.OsAccountType = await accountManager.getOsAccountType();
    // Obtain the user ID.
    let userId: number = await accountManager.getOsAccountLocalId();
    // Obtain the user type.
    let userType: number = accountType.valueOf();
    recoveryKey.getEnterpriseRecoveryKeyForResettingPin(userId, userType)
      .then((info: recoveryKey.EnterpriseRecoveryKeyInfo) => {
        console.info(`Succeeded in getting enterprise recovery key for resetting pin.`);
        // Print the enterprise recovery key and related encryption parameters.
        console.info(`EnterpriseRecoveryKeyInfo enterpriseRecoveryKey: ${buffer.from(info.enterpriseRecoveryKey)
          .toString('hex')}`);
        console.info(`EnterpriseRecoveryKeyInfo exportPublicKey: ${buffer.from(info.exportPublicKey)
          .toString('hex')}`);
        console.info(`EnterpriseRecoveryKeyInfo iv: ${buffer.from(info.iv).toString('hex')}`);
        console.info(`EnterpriseRecoveryKeyInfo tag: ${buffer.from(info.tag).toString('hex')}`);
      }).catch((err: BusinessError) => {
      console.error(`Failed to get enterprise recovery key for resetting pin. Code: ${err.code}, message: ${err.message}`);
    })
  } catch (e) {
    console.error(`Failed to getEnterpriseRecoveryKeyForResettingPin. Code: ${e.code}, message: ${e.message}`);
  }
}
```

#### recoveryKey.isRecoveryKeySupported

isRecoveryKeySupported(): boolean

Checks whether the device supports the recovery key for data decryption.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| boolean | Boolean value. If the device supports the recovery key for data decryption, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

try {
  let isSupported: boolean = recoveryKey.isRecoveryKeySupported();
  console.info(`Succeeded in determining whether the device supports RecoveryKey. isSupported: ${isSupported}`);
} catch (e) {
  console.error(`Failed to determine whether the device supports RecoveryKey. Code: ${e.code}, message: ${e.message}.`);
}
```

#### recoveryKey.isRecoveryKeyForResettingPinSupported

isRecoveryKeyForResettingPinSupported(): boolean

Checks whether the device supports the recovery key for resetting the lock screen password.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| boolean | Boolean value. If the device supports the recovery key for resetting the lock screen password, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

try {
  let isSupported: boolean = recoveryKey.isRecoveryKeyForResettingPinSupported();
  console.info(`Succeeded in determining whether the device supports RecoveryKey for reset pinCode. isSupported: ${isSupported}`);
} catch (e) {
  console.error(`Failed to determine whether the device supports RecoveryKey for reset pinCode. Code: ${e.code}, message: ${e.message}.`);
}
```

#### recoveryKey.isDataVolumeRecoveryKeySupported

isDataVolumeRecoveryKeySupported(): boolean

Checks whether the device supports the recovery key for data volume decryption.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.RecoveryKeyService

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| boolean | Boolean value. If the device supports the recovery key for data volume decryption, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { recoveryKey } from '@kit.EnterpriseDataGuardKit';

try {
  let isSupported: boolean = recoveryKey.isDataVolumeRecoveryKeySupported();
  console.info(`Succeeded in determining whether the device supports data volume RecoveryKey. isSupported: ${isSupported}`);
} catch (e) {
  console.error(`Failed to determine whether the device supports data volume RecoveryKey. Code: ${e.code}, message: ${e.message}.`);
}
```
