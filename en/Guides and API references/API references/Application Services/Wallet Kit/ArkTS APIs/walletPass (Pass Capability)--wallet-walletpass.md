---
title: "walletPass (Pass Capability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass
fileName: wallet-walletpass
lang: en
section: "Guides and API references > API references > Application Services > Wallet Kit > ArkTS APIs"
updated: "2026-12-02 11:54:55"
---
# walletPass (Pass Capability)

This module provides the capabilities for accessing Wallet Kit.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { walletPass } from '@kit.WalletKit';
```

#### WalletPassClient

Main entrance for accessing Wallet pass functions. All Wallet pass-related methods are accessed through this entrance.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

#### constructor

constructor(context: common.UIAbilityContext)

Constructor.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | **UIAbility** context. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);

  build() {
  }
}
```

#### queryPassDeviceInfo

queryPassDeviceInfo(passStr: string): Promise<string>

Queries the unique ID and supported capabilities of the current device, which are used to match activated passes on the HUAWEI Wallet server. When a pass is activated, the target device ID can be specified to enhance security.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format, where all values are of the string type. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **targetDeviceType**: target device type. The options are as follows: **phone**: mobile phone **wear**: wearable **all**: mobile phone and wearable - **queryCapabilitiesFlag**: Indicates whether to query the device for BLE/UWB/SLE capability support. By default, the query is not performed. The options are as follows: **0**: The query is not performed. **1**: The query is performed. - **autoPushPassFlag**: Indicates whether to automatically push the pass. By default, the pass is not automatically pushed. The options are as follows: **0**: The pass is not automatically pushed. **1**: The pass is automatically pushed. - **spOpenId**: ID associated with the developer account. This parameter is mandatory when **autoPushPassFlag** is set to **1**. |

**Returns**

| **Type** | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the device ID and device capabilities. The information is returned via a JSON string of the array type in key-value format. The keys are as follows: - **deviceType**: device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **passDeviceId**: combined identifier of the user account and device. - **deviceModel**: device model that is supported. - **passCapabilityVersion**: pass capability version number, which is used for compatibility processing. The initial value is **1**. - **deviceModelNumber**: device model number, which is used to obtain matched calibration data. - **deviceCapabilities**: set of the supported capabilities. In the result, whether NFC/BLE/UWB/SLE is supported is returned synchronously. - NFC: **0200** - NFC + BLE: **0201** - UWB: **0202** - SLE: **0203** - **openId**: account identifier. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200003 | The environment of the wallet is not ready. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010220003 | Pass service is temporarily unavailable. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |
| 1010200010 | Network connection error. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Device type.
  private targetDeviceType: string = '';

  queryPassDeviceInfo() {
    let passStr = JSON.stringify({
      passType: this.passType,
      targetDeviceType: this.targetDeviceType
    });
    this.walletPassClient.queryPassDeviceInfo(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in querying passDeviceInfo, result:${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to query passDeviceInfo, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### canAddPass

canAddPass(passStr: string): Promise<string>

Checks whether a pass can be activated on the current device and returns a result code.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **targetDeviceType**: target device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **all**: mobile phone and wearable |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return whether a pass can be activated. The information is returned via a JSON string of the array type in key-value format. The keys are as follows: - **passType**: service ID. - **deviceType**: device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **passDeviceId**: combined identifier of the user account and device. - **deviceModel**: device model that is supported. - **result**: result code. The options are as follows: **0**: The pass can be activated. **1**: The system version is out of date. **2**: The HUAWEI Wallet version is out of date. **3**: Both the system version and HUAWEI Wallet version are out of date. **4**: The watch system version is out of date. **5**: The HUAWEI Wallet version on the watch is out of date. **6**: Both the system version and HUAWEI Wallet version on the watch are out of date. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200003 | The environment of the wallet is not ready. |
| 1010200004 | The device does not support this card. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010200009 | The chip space is full, and no more cards can be added. |
| 1010200010 | Network connection error. |
| 1010220002 | The card already exists in the specified device. |
| 1010220003 | Pass service is temporarily unavailable. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |
| 1010200015 | This card is not available for a child account. |
| 1010200016 | This card is not available for the current country or region. |
| 1010220005 | The number of cards has reached the upper limit. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Device type.
  private targetDeviceType: string = '';

  canAddPass() {
    let passStr = JSON.stringify({
      passType: this.passType,
      targetDeviceType: this.targetDeviceType
    });
    this.walletPassClient.canAddPass(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in checking addPass, result:${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to check addPass, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### initWalletEnvironment

initWalletEnvironment(passStr: string): Promise<void>

Initializes HUAWEI Wallet and prompts a user to agree to the agreement for pass activation or sign in to their account.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format. The key can only be **targetDeviceType**. - **targetDeviceType**: target device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **all**: mobile phone and wearable |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200002 | Wallet app not found. |
| 1010200005 | The operation was canceled by the user. |
| 1010200011 | Failed to initialize the environment. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |
| 1010200017 | The Wallet app was closed by the user. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Device type.
  private targetDeviceType: string = '';

  initWalletEnvironment() {
    let passStr = JSON.stringify({
      targetDeviceType: this.targetDeviceType
    });
    this.walletPassClient.initWalletEnvironment(passStr).then(() => {
      // The API call is successful.
      console.info(`Succeeded in initiating walletEnvironment`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to initiate walletEnvironment, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### addPass

addPass(passStr: string): Promise<string>

Launches HUAWEI Wallet with the JSON web encryption (JWE) data and activates the pass as requested by a user.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **jweContent**: signature data package for pass activation, generated on your server. - **targetDeviceType**: target device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **autoPushPassFlag**: Indicates whether to automatically push the pass. By default, the pass is not automatically pushed. The options are as follows: - **0**: The pass is not automatically pushed. - **1**: The pass is automatically pushed. - **spOpenId**: ID associated with the developer account. This parameter is mandatory when **autoPushPassFlag** is set to **1**. - **style**: pass style for preview. The card style is used by default if this parameter is not passed. If this parameter is set to ticket, the ticket style is used. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the pass data. The information is returned via a JSON string in key-value format. The keys are as follows: - **passType**: service ID associated with the activated pass. - **serialNumber**: unique ID of the pass. - **deviceType**: type of the device on which the pass is activated. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **all**: mobile phone and wearable - **passDeviceId**: combined account-device identifier of the device on which the pass is activated. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200002 | Wallet app not found. |
| 1010200004 | The device does not support this card. |
| 1010200005 | The operation was canceled by the user. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010200009 | The chip space is full, and no more cards can be added. |
| 1010200012 | Duplicate request. |
| 1010220002 | The card already exists in the specified device. |
| 1010220003 | Pass service is temporarily unavailable. |
| 1010220401 | Failed to add the card because the signature verification failed. |
| 1010220402 | Failed to add the card because the data decryption failed. |
| 1010220403 | Failed to add the card because the instance ID does not exist. |
| 1010220404 | Failed to add the card because the instance ID has been used. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |
| 1010200015 | This card is not available for a child account. |
| 1010200016 | This card is not available for the current country or region. |
| 1010200017 | The Wallet app was closed by the user. |
| 1010220005 | The number of cards has reached the upper limit. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // JWE data, which needs to be obtained from the cloud.
  private jweContent: string = '';

  addPass() {
    let passStr = JSON.stringify({
      jweContent: this.jweContent
    });
    this.walletPassClient.addPass(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in adding pass, result:${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to add pass, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### queryPass

queryPass(passStr: string): Promise<string>

Checks whether a specified pass is activated on the current device.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **serialNumber**: unique identifier defined when your server applies for a pass. - **targetDeviceType**: target device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **all**: mobile phone and wearable |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the pass data. The information is returned via a JSON string of the array type in key-value format. The keys are as follows: - **passType**: service ID. - **serialNumber**: unique identifier of a pass. - **deviceType**: device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **passDeviceId**: combined identifier of the user account and device. - **deviceModel**: device model that is supported. - **cardStatus**: pass status. The options are as follows: **0**: available **1**: unavailable - **carKeyCapabilities**: actual capability set of the key. The options are as follows: **0200**: NFC **0201**: NFC + BLE **0202**: UWB **0203**: SLE - **passiveEntryFlag**: passive entry switch status for HUAWEI Wallet. The options are as follows: **1**: enabled **0**: disabled |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200003 | The environment of the wallet is not ready. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010220501 | No card that meets the search criteria is found. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Unique identifier of a pass.
  private serialNumber: string = '';

  queryPass() {
    let passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
    });
    this.walletPassClient.queryPass(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in querying pass, result: ${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to query pass, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### viewPass

viewPass(passStr: string): Promise<void>

Redirects a user to HUAWEI Wallet to check the details of an activated pass.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **serialNumber**: unique identifier defined when your server applies for a pass. - **targetDeviceType**: target device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 1010200002 | Wallet app not found. |
| 1010200013 | Operation failed because of an internal error. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Unique identifier of a pass.
  private serialNumber: string = '';

  async viewPass() {
    let passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
    });
    try {
      await this.walletPassClient.viewPass(passStr);
      // The API call is successful.
      console.info(`Succeeded in viewing pass`);
    } catch (err) {
      // The API call fails.
      console.error(`Failed to view pass, code:${err.code}, message:${err.message}`);
    }
  }

  build() {
  }
}
```

#### updatePass

updatePass(passStr: string): Promise<string>

Updates a pass.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **serialNumber**: unique identifier defined when your server applies for a pass. - **targetDeviceType**: target device type. The options are as follows: **phone**: mobile phone **wear**: wearable - **sleUpdateFlag**: NearLink update flag. By default, only the pass data is updated. The options are as follows: **0**: Update the pass data. **1**: Upgrade the Bluetooth key to a NearLink key. - **passiveEntryFlag**: passive entry switch status for HUAWEI Wallet. The options are as follows: **1**: enabled **0**: disabled |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the pass update result. The information is returned via a JSON string in key-value format. The key can only be **result**. - **result**: pass update result. The code **0** is returned if the update is successful. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200005 | The operation was canceled by the user. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010220003 | Pass service is temporarily unavailable. |
| 1010220004 | The card does not exist in the specified device. |
| 1010220701 | Failed to update the card because no update is detected. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |
| 1010200010 | Network connection error. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Unique identifier of a pass.
  private serialNumber: string = '';

  updatePass() {
    let passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
    });
    this.walletPassClient.updatePass(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in updating pass,result: ${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to update pass, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### deletePass

deletePass(passStr: string): Promise<string>

Deletes a pass.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| passStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **serialNumber**: unique identifier defined when your server applies for a pass. - **targetDeviceType**: target device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the pass deletion result. The information is returned via a JSON string in key-value format. The key can only be **result**. - **result**: pass deletion result. The code **0** is returned if the deletion is successful. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200005 | The operation was canceled by the user. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010200012 | Duplicate request. |
| 1010220003 | Pass service is temporarily unavailable. |
| 1010220004 | The card does not exist in the specified device. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |
| 1010200010 | Network connection error. |
| 1010220801 | Failed to delete the card because the signature verification failed. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Unique identifier of a pass.
  private serialNumber: string = '';

  deletePass() {
    let passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
    });
    this.walletPassClient.deletePass(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in deleting pass, result: ${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to delete pass, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### queryICCEConnectionState

queryICCEConnectionState(rkeStr: string): Promise<string>

Queries the car control connection status.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| rkeStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **serialNumber**: unique identifier defined when your server applies for a pass. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the connection status. The information is returned via a JSON string in key-value format. The keys are as follows: - **deviceType**: device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **passDeviceId**: combined identifier of the user account and device. - **deviceModel**: device model that is supported. - **connectionState**: connection status. The options are as follows: **0**: abnormal **1**: connecting **2**: connected **3**: not connected **4**: connection timed out **10**: not paired **11**: pairing **12**: paired - **authState**: authentication status. The options are as follows: **0**: not authenticated or authentication failed **1**: authentication succeeded - **connectionType**: connection type. The options are as follows: - **0201**: BLE - **0203**: SLE - **rkeCommandVersion**: supported command set version. The options are as follows: - **01**: default command set (existing Bluetooth commands) - **02**: ICCE standard command set - **0102**: default command set + ICCE standard command set - **passiveEntryFlag**: passive entry switch status for HUAWEI Wallet. The options are as follows: - **1**: enabled - **0**: disabled |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010220004 | The card does not exist in the specified device. |
| 1010220006 | Bluetooth permission is not granted. Applicable versions: 5.0.1(13)+ |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Unique identifier of a pass.
  private serialNumber: string = '';

  queryICCEConnectionState() {
    let passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
    });
    this.walletPassClient.queryICCEConnectionState(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in querying ICCEConnectionState, result: ${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to query ICCEConnectionState, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### startICCEConnection

startICCEConnection(rkeStr: string): Promise<string>

Connects to the car control system.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| rkeStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **serialNumber**: unique identifier defined when your server applies for a pass. - **targetDeviceType**: target device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **connectionAction**: action type for initiating a connection. The options are as follows: - **0**: Initiate background pairing. - **1**: Initiate a connection. - **2**: Launch the pairing screen in HUAWEI Wallet and request user authorization. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the connection result. The information is returned via a JSON string in key-value format. The keys are as follows: **result**: request result. The options are as follows: **0**: paired and connected **1**: paired but not connected **2**: not paired **deviceType**: device type. The options are as follows: **phone**: mobile phone **wear**: wearable **passDeviceId**: combined identifier of the user account and device. **deviceModel**: device model that is supported. **connectionState**: connection status. The options are as follows: **0**: abnormal **1**: connecting **2**: connected **3**: not connected **4**: connection timed out **10**: not paired **11**: pairing **12**: paired **authState**: authentication status. The options are as follows: **0**: not authenticated or authentication failed **1**: authentication succeeded **reasonCode**: exception cause code, which is returned only when the value of **result** is **2**. The value is as follows: **1**: NearLink is not enabled on the watch. **connectionType**: connection type. The options are as follows: **0201**: BLE **0203**: SLE |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200005 | The operation was canceled by the user. Applicable versions: 5.0.1(13)+ |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010200010 | Network connection error. |
| 1010200012 | Duplicate request. |
| 1010221001 | Connection failed because the pairing code is not obtained. |
| 1010220004 | The card does not exist in the specified device. |
| 1010220006 | Bluetooth permission is not granted. Applicable versions: 5.0.1(13)+ |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Unique identifier of a pass.
  private serialNumber: string = '';

  startICCEConnection() {
    let passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
    });
    this.walletPassClient.startICCEConnection(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in starting ICCEConnection, result: ${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to start ICCEConnection, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### registerICCEListener

registerICCEListener(rkeStr: string, eventNotifyListener: rpc.RemoteObject): Promise<string>

Registers a listener.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| rkeStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **registerName**: name of the app for which a listener needs to be registered, which is usually the app package name. - **rkeCommandVersion**: supported command set version. The options are as follows: - **01**: default command set (existing Bluetooth commands) - **02**: ICCE standard command set - **0102**: default command set + ICCE standard command set |
| eventNotifyListener | [rpc.RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#remoteobject) | Yes | Callback event in [rpc.RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#remoteobject) format. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the registration result. The information is returned via a JSON string in key-value format. The key can only be **result**. **result**: registration result. The code **0** is returned if the registration is successful. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010221101 | Registration failed because of duplicate register name. |
| 1010200012 | Duplicate request. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { rpc } from '@kit.IPCKit';

// Registered callback object.
class ICCECallBack extends rpc.RemoteObject {
  constructor() {
    super('ICCECallBack');
  }

  async onRemoteMessageRequest(code: number, data: rpc.MessageSequence, reply: rpc.MessageSequence): Promise<boolean> {
    // Data sent by Wallet is received, and data communication can be performed.
    console.info(`OnRemoteMessageRequest successed, code: ${code} data: ${data.readString()}`);
    reply.writeString('Test');
    return true;
  }
}

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Registered callback object.
  private callback: rpc.RemoteObject | null = null;
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Registered name. The package name is recommended.
  private registerName: string = '';

  registerICCEListener() {
    let passStr = JSON.stringify({
      passType: this.passType,
      registerName: this.registerName
    });
    this.callback = new ICCECallBack();
    this.walletPassClient.registerICCEListener(passStr, this.callback).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in registering ICCEListener, result: ${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to register ICCEListener, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### unregisterICCEListener

unregisterICCEListener(rkeStr: string): Promise<string>

Unregisters a listener.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| rkeStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **registerName**: name of the app for which a listener needs to be registered, which is usually the app package name. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the unregistration result. The information is returned via a JSON string in key-value format. The key can only be **result**. **result**: unregistration result. The code **0** is returned if the unregistration is successful. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010221201 | The registration may have been unregistered before. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { rpc } from '@kit.IPCKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Registered callback object.
  private callback: rpc.RemoteObject | null = null;
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Registered name. The package name is recommended.
  private registerName: string = '';

  unregisterICCEListener() {
    let passStr = JSON.stringify({
      passType: this.passType,
      registerName: this.registerName
    });

    this.walletPassClient.unregisterICCEListener(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in unregistering ICCEListener, result: ${result}`);
      this.callback = null;
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to unregister ICCEListener, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```

#### sendICCERKEMessage

sendICCERKEMessage(rkeStr: string): Promise<string>

Sends car control commands.

This API uses a promise to return the result.

Multi-thread calls are not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.Payment.Wallet

**Since:** 5.0.0(12)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| rkeStr | string | Yes | Information passed via a JSON string in key-value format. The keys are as follows: - **passType**: service ID registered when applying for Wallet Kit in AppGallery Connect. - **serialNumber**: unique identifier defined when your server applies for a pass. - **rkeCommand**: command. - **encryptFlag**: encryption flag. The options are as follows: **0**: Encryption is not required. **1**: Encryption based on the channel session key is required. - **directionFlag**: direction flag. The options are as follows: **0**: Report the result. **1**: Send a command. - **targetDeviceType**: target device type. The options are as follows: **phone**: mobile phone **wear**: wearable - **responseFlag**: response flag. The options are as follows: **0**: No restriction is imposed on whether the peer responds. **1**: The peer is not allowed to respond. - **asyncFlag**: synchronous/asynchronous response flag. The options are as follows: **0**: synchronous response **1**: asynchronous response |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the car control command sending result. The information is returned via a JSON string in key-value format. The keys are as follows: - **deviceType**: device type. The options are as follows: - **phone**: mobile phone - **wear**: wearable - **passDeviceId**: combined identifier of the user account and device. - **deviceModel**: device model that is supported. - **result**: car control command sending result, which is returned immediately when the command reaches the car control system. The value is as follows: - **0**: The command is sent successfully. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 1010200001 | No permission to access the Wallet APIs. |
| 1010200002 | Wallet app not found. |
| 1010200006 | The device's remote paired watch cannot be connected. |
| 1010200012 | Duplicate request. |
| 1010220004 | The card does not exist in the specified device. |
| 1010220006 | Bluetooth permission is not granted. Applicable versions: 5.0.1(13)+ |
| 1010221301 | Failed to send the RKE message because of a connection failure. |
| 1010221302 | Failed to send the RKE message because of an authentication failure. |
| 1010200013 | Operation failed because of an internal error. |
| 1010200014 | The Wallet APIs can be called by the device owner only. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { walletPass } from '@kit.WalletKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  // Perform initialization. The UIAbilityContext of the app needs to be passed.
  private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
  // Unique identifier of a pass.
  private serialNumber: string = '';
  // Service ID registered when applying for Wallet Kit.
  private passType: string = '';
  // Car control command.
  private rkeCommand: string = '';

  sendICCERKEMessage() {
    let passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber,
      rkeCommand: this.rkeCommand,
      encryptFlag: '0',
      directionFlag: '1'
    });
    this.walletPassClient.sendICCERKEMessage(passStr).then((result: string) => {
      // The API call is successful.
      console.info(`Succeeded in sending ICCERKEMessage, result: ${result}`);
    }).catch((err: BusinessError) => {
      // The API call fails.
      console.error(`Failed to send ICCERKEMessage, code:${err.code}, message:${err.message}`);
    })
  }

  build() {
  }
}
```
