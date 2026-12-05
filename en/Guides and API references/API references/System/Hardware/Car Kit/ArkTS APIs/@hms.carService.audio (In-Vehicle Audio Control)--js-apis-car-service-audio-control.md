---
title: "@hms.carService.audio (In-Vehicle Audio Control)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-car-service-audio-control
fileName: js-apis-car-service-audio-control
lang: en
section: "Guides and API references > API references > System > Hardware > Car Kit > ArkTS APIs"
updated: "2026-12-02 12:01:32"
---
# @hms.carService.audio (In-Vehicle Audio Control)

This module provides developers with a set of in-vehicle audio capabilities, including audio capability query, mic-enabled karaoke management, mic-free karaoke management, and spatial audio effect settings, helping users achieve personalized in-vehicle audio experience.

**Since:** 26.0.1

#### Modules to Import

```
import { autoAudio } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { Callback } from '@ohos.base';
```

#### autoAudio.queryAudioAbilities

queryAudioAbilities(): Promise<Record<string, string>>

Queries the audio capabilities supported by the CDC and returns the capability key-value pairs. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<Record<string, string>> | Promise used to return the key-value pairs of audio capabilities supported by the CDC. The key is the capability name, and the value is the capability configuration value. |

The following table describes the keys and values in the key-value pair returned by **queryAudioAbilities**.

| Key | Name | Value Description |
| --- | --- | --- |
| AMPLIFIER_CLASS | Power amplifier category | **0**: Huawei power amplifier **1**: third-party power amplifier |
| AUDIO_VIVID_SUPPORT | Whether to support AudioVivid | **0**: not supported **1**: supported |
| MULTI_CHANNEL_SUPPORT | Multi-channel support | **0**: Multi-channel is not supported. **1**: 7.1 audio channel is supported. **2**: 7.1.4 audio channel is supported. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let abilities: Record<string, string> = await autoAudio.queryAudioAbilities();
  hilog.info(0x0000, 'testTag', `queryAudioAbilities success, abilities: ${JSON.stringify(abilities)}`);
  if (abilities.MIC_FREE_KARAOKE !== undefined && abilities.MIC_FREE_KARAOKE !== '0') {
    hilog.info(0x0000, 'testTag', 'Mic-free karaoke is supported');
  }
} catch (e) {
  hilog.error(0x0000, 'testTag', `queryAudioAbilities error, error code: ${e}`);
}
```

#### autoAudio.getKaraokeManager

getKaraokeManager(): KaraokeManager

Obtains the **KaraokeManager** instance. Before using the mic-enabled karaoke function, your app needs to call this API to obtain the instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| [KaraokeManager](#karaokemanager) | **KaraokeManager** instance. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let karaokeManager: autoAudio.KaraokeManager = autoAudio.getKaraokeManager();
  if (karaokeManager == null) {
    hilog.error(0x0000, 'testTag', `getKaraokeManager failed`);
  } else {
    hilog.info(0x0000, 'testTag', `getKaraokeManager success!`);
  }
} catch (e) {
  hilog.error(0x0000, 'testTag', `getKaraokeManager, error code: ${e}`);
}
```

#### KaraokeManager

Provides the mic-enabled karaoke manager, which allows you to enable or disable mic-enabled karaoke, query the mic-enabled karaoke switch status, and subscribe to or unsubscribe from switch status change events.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

#### setSwitchStatus

setSwitchStatus(status: boolean): Promise<boolean>

Enables or disables mic-enabled karaoke. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| status | boolean | Yes | Mic-enabled karaoke switch status. The value **true** indicates that mic-enabled karaoke is enabled, and the value **false** indicates that mic-enabled karaoke is disabled. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the switching succeeds, and the value **false** indicates that the switching fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let karaokeManager: autoAudio.KaraokeManager = autoAudio.getKaraokeManager();
  let result: boolean = await karaokeManager.setSwitchStatus(true);
  if (result) {
    hilog.info(0x0000, 'testTag', 'Set karaoke switch status succeeded');
  } else {
    hilog.error(0x0000, 'testTag', 'Set karaoke switch status failed');
  }
} catch (e) {
  hilog.error(0x0000, 'testTag', `set switch status error, error code: ${e}`);
}
```

#### getSwitchStatus

getSwitchStatus(): Promise<boolean>

Obtains the current mic-enabled karaoke switch status. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that mic-enabled karaoke is enabled, and the value **false** indicates that mic-enabled karaoke is disabled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let karaokeManager: autoAudio.KaraokeManager = autoAudio.getKaraokeManager();
  let status: boolean = await karaokeManager.getSwitchStatus();
  hilog.info(0x0000, 'testTag', `Current karaoke switch status: ${status}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `get switch status error, error code: ${e}`);
}
```

#### onSwitchStatusChange

onSwitchStatusChange(callback: Callback<boolean>): void

Subscribes to the mic-enabled karaoke switch status changes. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<boolean> | Yes | Callback used to return the result. When the mic-enabled karaoke switch status changes, the system triggers the callback and returns the latest switch status. The value **true** indicates that mic-enabled karaoke is enabled, and the value **false** indicates that mic-enabled karaoke is disabled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let karaokeManager: autoAudio.KaraokeManager = autoAudio.getKaraokeManager();
  const switchCallback = (status: boolean) => {
    hilog.info(0x0000, 'testTag', `Karaoke switch status changed: ${status}`);
    if (status) {
      // The mic-enabled karaoke function is enabled.
    } else {
      // The mic-enabled karaoke function is disabled.
    }
  };
  karaokeManager.onSwitchStatusChange(switchCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener registered...');
  // The following is used for the callback test.
  await sleep(100);
  await karaokeManager.setSwitchStatus(true);
  await sleep(100);
  await karaokeManager.setSwitchStatus(false);
  await sleep(100);
  karaokeManager.offSwitchStatusChange(switchCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener unregistered...');
  await karaokeManager.setSwitchStatus(true);
  await sleep(100);
} catch (e) {
  hilog.error(0x0000, 'testTag', `on switch status change error, error code: ${e}`);
}
```

#### offSwitchStatusChange

offSwitchStatusChange(callback?: Callback<boolean>): void

Unsubscribes from the mic-enabled karaoke switch status changes.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<boolean> | No | Callback to unsubscribe. If this parameter is not passed, all subscribed callbacks for mic-enabled karaoke switch status changes are canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

Unsubscribe from a specified callback.

```
try {
  let karaokeManager: autoAudio.KaraokeManager = autoAudio.getKaraokeManager();
  karaokeManager.onSwitchStatusChange(switchCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener registered...');
  karaokeManager.offSwitchStatusChange(switchCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener unregistered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `off switch status change error, error code: ${e}`);
}
```

Unsubscribe from all callbacks.

```
try {
  let karaokeManager: autoAudio.KaraokeManager = autoAudio.getKaraokeManager();
  karaokeManager.onSwitchStatusChange(switchCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener registered...');
  karaokeManager.offSwitchStatusChange();
  hilog.info(0x0000, 'testTag', 'switchStatusChange all listeners unregistered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `off switch status change error, error code: ${e}`);
}
```

#### KaraokeEffect

Enumerates the audio effect types supported by mic-free karaoke.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| KTV | 0 | KTV effect. |
| BATHROOM | 1 | Bathroom effect. |
| MUSICAL_FESTIVAL | 2 | Musical festival effect. |
| RECORDING_STUDIO | 3 | Recording studio effect. |

#### autoAudio.getMicFreeKaraokeManager

getMicFreeKaraokeManager(): MicFreeKaraokeManager

Obtains a **MicFreeKaraokeManager** instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| [MicFreeKaraokeManager](#micfreekaraokemanager) | **MicFreeKaraokeManager** instance. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let karaokeManager: autoAudio.MicFreeKaraokeManager = autoAudio.getMicFreeKaraokeManager();
  if (karaokeManager == null) {
    hilog.error(0x0000, 'testTag', `getMicFreeKaraokeManager failed`);
  } else {
    hilog.info(0x0000, 'testTag', `getMicFreeKaraokeManager success!`);
  }
} catch (e) {
  hilog.error(0x0000, 'testTag', `getMicFreeKaraokeManager error, error code: ${e}`);
}
```

#### MicFreeKaraokeManager

Provides the mic-free karaoke manager, which allows you to check whether a device supports mic-free karaoke, enable or disable mic-free karaoke, set or obtain the human voice volume, set or obtain the mic-free karaoke audio effect, query the payment and subscription status of the right, and listen for changes in the switch status, human voice volume, and sound effect.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

#### isSupported

isSupported(): Promise<boolean>

Checks whether a device supports mic-free karaoke. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the device supports the mic-free karaoke function, and the value **false** indicates that the device does not support this function. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let supported: boolean = await karaokeManager.isSupported();
  hilog.info(0x0000, 'testTag', `isSupported: ${supported}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `isSupported error, error code: ${e}`);
}
```

#### setSwitchStatus

setSwitchStatus(status: boolean): Promise<boolean>

Sets the status of the mic-free karaoke switch. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| status | boolean | Yes | Status of the mic-free karaoke switch. The value **true** indicates that the switch is enabled, and the value **false** indicates that the switch is disabled. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the setting succeeds, and the value **false** indicates that the setting fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let result: boolean = await karaokeManager.setSwitchStatus(true);
  hilog.info(0x0000, 'testTag', `setSwitchStatus result: ${result}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `setSwitchStatus error, error code: ${e}`);
}
```

#### getSwitchStatus

getSwitchStatus(): Promise<boolean>

Obtains the status of the mic-free karaoke switch. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that mic-free karaoke is enabled, and the value **false** indicates that mic-free karaoke is disabled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let status: boolean = await karaokeManager.getSwitchStatus();
  hilog.info(0x0000, 'testTag', `getSwitchStatus: ${status}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `getSwitchStatus error, error code: ${e}`);
}
```

#### setVocalVolume

setVocalVolume(volume: number): Promise<boolean>

Sets the human voice volume for mic-free karaoke. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| volume | number | Yes | Human voice volume. The value range is [0, 100]. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the setting succeeds, and the value **false** indicates that the setting fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let result: boolean = await karaokeManager.setVocalVolume(50);
  hilog.info(0x0000, 'testTag', `setVocalVolume result: ${result}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `setVocalVolume error, error code: ${e}`);
}
```

#### getVocalVolume

getVocalVolume(): Promise<number>

Obtains the human voice volume for mic-free karaoke. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the current human voice volume. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let volume: number = await karaokeManager.getVocalVolume();
  hilog.info(0x0000, 'testTag', `getVocalVolume: ${volume}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `getVocalVolume error, error code: ${e}`);
}
```

#### setKaraokeEffect

setKaraokeEffect(karaokeEffect: KaraokeEffect): Promise<boolean>

Sets the audio effect for mic-free karaoke. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| karaokeEffect | [KaraokeEffect](#karaokeeffect) | Yes | Audio effect for mic-free karaoke. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the setting succeeds, and the value **false** indicates that the setting fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let result: boolean = await karaokeManager.setKaraokeEffect(autoAudio.KaraokeEffect.KTV);
  hilog.info(0x0000, 'testTag', `setKaraokeEffect result: ${result}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `setKaraokeEffect error, error code: ${e}`);
}
```

#### getKaraokeEffect

getKaraokeEffect(): Promise<KaraokeEffect>

Obtains the audio effect for mic-free karaoke. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[KaraokeEffect](#karaokeeffect)> | Promise used to return the audio effect for mic-free karaoke. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let effect: autoAudio.KaraokeEffect = await karaokeManager.getKaraokeEffect();
  hilog.info(0x0000, 'testTag', `getKaraokeEffect: ${effect}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `getKaraokeEffect error, error code: ${e}`);
}
```

#### needPay

needPay(): Promise<boolean>

Checks whether the mic-free karaoke function requires payment. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that payment is required, and the value **false** indicates that payment is not required. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let needPay: boolean = await karaokeManager.needPay();
  hilog.info(0x0000, 'testTag', `needPay: ${needPay}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `needPay error, error code: ${e}`);
}
```

#### isLicenseSubscribed

isLicenseSubscribed(): Promise<boolean>

Queries the subscription status of the right. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the right has been subscribed to, and the value **false** indicates that the right has not been subscribed to. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let subscribed: boolean = await karaokeManager.isLicenseSubscribed();
  hilog.info(0x0000, 'testTag', `isLicenseSubscribed: ${subscribed}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `isLicenseSubscribed error, error code: ${e}`);
}
```

#### onSwitchStatusChange

onSwitchStatusChange(callback: Callback<boolean>): void

Subscribes to the mic-free karaoke switch status changes. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<boolean> | Yes | Callback used to return the result. The value **true** indicates that mic-free karaoke is enabled, and the value **false** indicates the opposite. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  karaokeManager.onSwitchStatusChange(switchStatusCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener registered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `onSwitchStatusChange error, error code: ${e}`);
}
```

#### offSwitchStatusChange

offSwitchStatusChange(callback?: Callback<boolean>): void

Unsubscribes from the mic-free karaoke switch status changes.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<boolean> | No | Callback used for unsubscription. If no callback is passed, all listeners for the event are canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  karaokeManager.onSwitchStatusChange(switchStatusCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener registered...');
  karaokeManager.offSwitchStatusChange(switchStatusCallback);
  hilog.info(0x0000, 'testTag', 'switchStatusChange listener unregistered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `offSwitchStatusChange error, error code: ${e}`);
}
```

#### onVocalVolumeChange

onVocalVolumeChange(callback: Callback<number>): void

Subscribes to human voice volume changes for mic-free karaoke. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<number> | Yes | Callback used to return the result. The callback parameter is the current human voice volume. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  karaokeManager.onVocalVolumeChange(vocalVolumeCallback);
  hilog.info(0x0000, 'testTag', 'vocalVolumeChange listener registered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `onVocalVolumeChange error, error code: ${e}`);
}
```

#### offVocalVolumeChange

offVocalVolumeChange(callback?: Callback<number>): void

Unsubscribes from human voice volume changes for mic-free karaoke.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<number> | No | Callback used for unsubscription. If no callback is passed, all listeners for the event are canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  karaokeManager.offVocalVolumeChange(vocalVolumeCallback);
  hilog.info(0x0000, 'testTag', 'vocalVolumeChange listener registered...');
  karaokeManager.offVocalVolumeChange();
  hilog.info(0x0000, 'testTag', 'vocalVolumeChange listener unregistered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `offVocalVolumeChange error, error code: ${e}`);
}
```

#### onSoundEffectChange

onSoundEffectChange(callback: Callback<KaraokeEffect>): void

Subscribes to audio effect changes for mic-free karaoke. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[KaraokeEffect](#karaokeeffect)> | Yes | Callback used to return the result. The callback parameter is the current karaoke audio effect. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  karaokeManager.onSoundEffectChange(soundEffectCallback);
  hilog.info(0x0000, 'testTag', 'soundEffectChange listener registered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `onSoundEffectChange error, error code: ${e}`);
}
```

#### offSoundEffectChange

offSoundEffectChange(callback?: Callback<KaraokeEffect>): void

Unsubscribes from audio effect changes for mic-free karaoke.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[KaraokeEffect](#karaokeeffect)> | No | Callback used for unsubscription. If no callback is passed, all listeners for the event are canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  karaokeManager.offSoundEffectChange(soundEffectCallback);
  hilog.info(0x0000, 'testTag', 'soundEffectChange listener registered...');
  karaokeManager.offSoundEffectChange();
  hilog.info(0x0000, 'testTag', 'soundEffectChange listener unregistered...');
} catch (e) {
  hilog.error(0x0000, 'testTag', `offSoundEffectChange error, error code: ${e}`);
}
```

#### SpatialAudioEffect

Enumerates the types of available cockpit spatial audio effects.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| NO_EFFECT | 0 | No effect. |
| HUAWEI_SOUND_SPATIAL_EFFECT | 1 | System spatial audio effect. |
| NORMAL_SPATIAL_EFFECT | 2 | Common spatial audio effect. |

#### autoAudio.getSpatialAudioManager

getSpatialAudioManager(): SpatialAudioManager

Obtains a **SpatialAudioManager** instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns:**

| Type | Description |
| --- | --- |
| [SpatialAudioManager](#spatialaudiomanager) | **SpatialAudioManager** instance. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let spatialAudioManager: autoAudio.SpatialAudioManager = autoAudio.getSpatialAudioManager();
  if (spatialAudioManager == null) {
    hilog.error(0x0000, 'testTag', `getSpatialAudioManager failed`);
  } else {
    hilog.info(0x0000, 'testTag', `getSpatialAudioManager success!`);
  }
} catch (e) {
  hilog.error(0x0000, 'testTag', `getSpatialAudioManager, error code: ${e}`);
}
```

#### SpatialAudioManager

Cockpit spatial audio manager, which provides the capability of setting the cockpit spatial audio effect.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

#### setSpatialAudioEffect

setSpatialAudioEffect(spatialAudioEffect: SpatialAudioEffect): Promise<boolean>

Sets the cockpit spatial audio effect. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_CAR_AUDIO

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| spatialAudioEffect | [SpatialAudioEffect](#spatialaudioeffect) | Yes | Cockpit spatial audio effect. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the setting succeeds, and the value **false** indicates that the setting fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1027500001 | System internal error. |

**Example:**

```
try {
  let spatialAudioManager: autoAudio.SpatialAudioManager = autoAudio.getSpatialAudioManager();
  let result: boolean = await spatialAudioManager.setSpatialAudioEffect(autoAudio.SpatialAudioEffect.NORMAL_SPATIAL_EFFECT);
  if (result) {
    hilog.info(0x0000, 'testTag', 'Set spatial audio effect succeeded');
  } else {
    hilog.error(0x0000, 'testTag', 'Set spatial audio effect failed');
  }
} catch (e) {
  hilog.error(0x0000, 'testTag', `set spatial audio effect error, error code: ${e}`);
}
```
