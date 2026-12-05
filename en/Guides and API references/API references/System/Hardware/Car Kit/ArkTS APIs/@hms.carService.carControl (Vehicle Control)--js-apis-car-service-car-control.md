---
title: "@hms.carService.carControl (Vehicle Control)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-car-service-car-control
fileName: js-apis-car-service-car-control
lang: en
section: "Guides and API references > API references > System > Hardware > Car Kit > ArkTS APIs"
updated: "2026-12-02 12:01:42"
---
# @hms.carService.carControl (Vehicle Control)

This module provides vehicle control capabilities for apps, covering common APIs for vehicle control items, such as ambient light control, chassis status query (steering wheel angle and accelerator or brake pedal position), and fuel system status query (remaining fuel level). Different vehicle control items are represented as signals. Common APIs have been encapsulated based on vehicle control items and do not need to follow the names of underlying signals.

**Since:** 26.0.1

#### Modules to Import

```
import { carControl } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
```

#### carControl.getCoreManager

getCoreManager(): CoreManager

Obtains a core manager instance for vehicle control.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| [CoreManager](#coremanager) | Core manager instance for vehicle control. |

1. Before using capabilities such as ambient light control, chassis status query, and fuel system status query, your app needs to call this API to obtain the instance.
2. The vehicle control functions vary depending on the hardware capability of the vehicle model. This module does not provide an independent **isSupported** API or a capability list query API. Whether a vehicle model supports a specific capability depends on the actual calling result.
3. Before calling **sendpartitioncolor()** or **sendpartitionbrightness()** to set the partition color or brightness, you can call **sendAtmosphereLampMode(1)** to switch the ambient light to the custom mode (mode 1) for the settings to take effect. This API is idempotent. That is, if this API is called again when the custom mode is already in effect, the calling is successful and has no side effect. The preset mode is closely related to the vehicle model and is not open to external systems.

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  if (coreManager == null) {
    hilog.error(0x0000, 'testTag', 'getCoreManager failed');
  } else {
    hilog.info(0x0000, 'testTag', 'getCoreManager success!');
  }
} catch (e) {
  hilog.error(0x0000, 'testTag', `getCoreManager error, error code: ${e}`);
}
```

#### CoreManager

Core manager for vehicle control, which provides capabilities such as ambient light control, chassis status query (steering wheel angle and accelerator or brake pedal position), and fuel system status query (remaining fuel level).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

#### sendAtmosphereLampMode

sendAtmosphereLampMode(mode: number): Promise<void>

Sets the ambient light mode. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.CONTROL_INTERIOR_LIGHT

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | number | Yes | Mode to be set. The value can only be **0** (disabled) or **1** (custom mode). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022610000 | Parameter check failed. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022640000 | Driving safety strategy denied. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022670000 | TLV encoding or decoding failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  // Enter the custom mode to make the partition color or brightness settings take effect.
  await coreManager.sendAtmosphereLampMode(1);
  hilog.info(0x0000, 'testTag', 'sendAtmosphereLampMode success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `sendAtmosphereLampMode error, error code: ${e}`);
}
```

#### receiveAtmosphereLampMode

receiveAtmosphereLampMode(): Promise<number>

Obtains the current ambient light mode. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.INTERIOR_LIGHT_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the current ambient light mode. The value **0** indicates that the function is disabled, and the value **1** indicates the custom mode. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let mode: number = await coreManager.receiveAtmosphereLampMode();
  hilog.info(0x0000, 'testTag', `receiveAtmosphereLampMode: ${mode}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `receiveAtmosphereLampMode error, error code: ${e}`);
}
```

#### sendPartitionColor

sendPartitionColor(partition: Partition, color: RgbColor): Promise<void>

Sets the color of a specified partition. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.CONTROL_INTERIOR_LIGHT

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |
| color | [RgbColor](#rgbcolor) | Yes | Color to be set. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022610000 | Parameter check failed. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022640000 | Driving safety strategy denied. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022670000 | TLV encoding or decoding failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let color: carControl.RgbColor = { red: 255, green: 0, blue: 0 };
  await coreManager.sendPartitionColor(carControl.Partition.CEILING, color);
  hilog.info(0x0000, 'testTag', 'sendPartitionColor success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `sendPartitionColor error, error code: ${e}`);
}
```

#### receivePartitionColor

receivePartitionColor(partition: Partition): Promise<RgbColor>

Obtains the current color of a specified partition. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.INTERIOR_LIGHT_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[RgbColor](#rgbcolor)> | Promise used to return the current color of the partition. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022610000 | Parameter check failed. |
| 1022620000 | Signal operation failed. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022670000 | TLV encoding or decoding failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let color: carControl.RgbColor = await coreManager.receivePartitionColor(carControl.Partition.CEILING);
  hilog.info(0x0000, 'testTag', `receivePartitionColor: ${JSON.stringify(color)}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `receivePartitionColor error, error code: ${e}`);
}
```

#### subscribePartitionColor

subscribePartitionColor(partition: Partition, callback: ColorCallback): void

Subscribes to color change events of a specified partition. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.INTERIOR_LIGHT_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |
| callback | [ColorCallback](#colorcallback) | Yes | Color change callback. In the same app process, only one subscription callback is allowed for the same signal. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

After the subscription, call [unsubscribePartitionColor](#unsubscribepartitioncolor)**()** to cancel the subscription when the listener is no longer needed. Otherwise, the callback object cannot be released, causing memory leaks.

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  const colorCallback: carControl.ColorCallback = {
    onColorChangeSignal: (color: carControl.RgbColor) => {
      hilog.info(0x0000, 'testTag', `color changed: ${JSON.stringify(color)}`);
    },
    onErrorSignal: (errorCode: number) => {
      hilog.error(0x0000, 'testTag', `color change error, error code: ${errorCode}`);
    }
  };
  coreManager.subscribePartitionColor(carControl.Partition.CEILING, colorCallback);
  hilog.info(0x0000, 'testTag', 'subscribePartitionColor success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `subscribePartitionColor error, error code: ${e}`);
}
```

#### unsubscribePartitionColor

unsubscribePartitionColor(partition: Partition): void

Unsubscribes from color change events of a specified partition.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.INTERIOR_LIGHT_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022610000 | Parameter check failed. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022650000 | IPC failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  coreManager.unsubscribePartitionColor(carControl.Partition.CEILING);
  hilog.info(0x0000, 'testTag', 'unsubscribePartitionColor success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `unsubscribePartitionColor error, error code: ${e}`);
}
```

#### sendPartitionBrightness

sendPartitionBrightness(partition: Partition, brightness: number): Promise<void>

Sets the brightness of a specified partition. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.CONTROL_INTERIOR_LIGHT

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |
| brightness | number | Yes | Brightness value. The value must be an integer ranging from 0 to 100, where **0** indicates the darkest and **100** indicates the brightest. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022610000 | Parameter check failed. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022640000 | Driving safety strategy denied. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022670000 | TLV encoding or decoding failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  await coreManager.sendPartitionBrightness(carControl.Partition.CEILING, 50);
  hilog.info(0x0000, 'testTag', 'sendPartitionBrightness success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `sendPartitionBrightness error, error code: ${e}`);
}
```

#### receivePartitionBrightness

receivePartitionBrightness(partition: Partition): Promise<number>

Obtains the current brightness of a specified partition. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.INTERIOR_LIGHT_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the current brightness of the partition. The value range is [0, 100]. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022610000 | Parameter check failed. |
| 1022620000 | Signal operation failed. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let brightness: number = await coreManager.receivePartitionBrightness(carControl.Partition.CEILING);
  hilog.info(0x0000, 'testTag', `receivePartitionBrightness: ${brightness}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `receivePartitionBrightness error, error code: ${e}`);
}
```

#### subscribePartitionBrightness

subscribePartitionBrightness(partition: Partition, callback: IntegerCallback): void

Subscribes to brightness change events of a specified partition. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.INTERIOR_LIGHT_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |
| callback | [IntegerCallback](#integercallback) | Yes | Brightness change callback. In the same app process, only one subscription callback is allowed for the same signal. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

After the subscription, call [unsubscribePartitionBrightness](#unsubscribepartitionbrightness)**()** to cancel the subscription when the listener is no longer needed. Otherwise, the callback object cannot be released, causing memory leaks.

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  const brightnessCallback: carControl.IntegerCallback = {
    onIntegerChangeSignal: (value: number) => {
      hilog.info(0x0000, 'testTag', `brightness changed: ${value}`);
    },
    onIntegerErrorSignal: (errorCode: number) => {
      hilog.error(0x0000, 'testTag', `brightness change error, error code: ${errorCode}`);
    }
  };
  coreManager.subscribePartitionBrightness(carControl.Partition.CEILING, brightnessCallback);
  hilog.info(0x0000, 'testTag', 'subscribePartitionBrightness success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `subscribePartitionBrightness error, error code: ${e}`);
}
```

#### unsubscribePartitionBrightness

unsubscribePartitionBrightness(partition: Partition): void

Unsubscribes from brightness change events of a specified partition.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.INTERIOR_LIGHT_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| partition | [Partition](#partition) | Yes | Target partition. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022610000 | Parameter check failed. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022650000 | IPC failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  coreManager.unsubscribePartitionBrightness(carControl.Partition.CEILING);
  hilog.info(0x0000, 'testTag', 'unsubscribePartitionBrightness success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `unsubscribePartitionBrightness error, error code: ${e}`);
}
```

#### getSteeringWheelAngle

getSteeringWheelAngle(): Promise<number>

Obtains the steering wheel angle. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.STEERINGWHEEL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the steering wheel angle. The value ranges from –1023 to 1023, in degrees. A negative value indicates a clockwise rotation, and a positive value indicates a counterclockwise rotation. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let angle: number = await coreManager.getSteeringWheelAngle();
  hilog.info(0x0000, 'testTag', `getSteeringWheelAngle: ${angle}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `getSteeringWheelAngle error, error code: ${e}`);
}
```

#### subscribeSteeringWheelAngle

subscribeSteeringWheelAngle(callback: FloatCallback): void

Subscribes to steering wheel angle change events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.STEERINGWHEEL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [FloatCallback](#floatcallback) | Yes | Angle change callback. In the same app process, only one subscription callback is allowed for the same signal. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

After the subscription, call [unsubscribeSteeringWheelAngle](#unsubscribesteeringwheelangle)**()** to cancel the subscription when the listener is no longer needed. Otherwise, the callback object cannot be released, causing memory leaks.

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  const angleCallback: carControl.FloatCallback = {
    onFloatChangeSignal: (value: number) => {
      hilog.info(0x0000, 'testTag', `steering wheel angle changed: ${value}`);
    },
    onFloatErrorSignal: (errorCode: number) => {
      hilog.error(0x0000, 'testTag', `steering wheel angle change error, error code: ${errorCode}`);
    }
  };
  coreManager.subscribeSteeringWheelAngle(angleCallback);
  hilog.info(0x0000, 'testTag', 'subscribeSteeringWheelAngle success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `subscribeSteeringWheelAngle error, error code: ${e}`);
}
```

#### unsubscribeSteeringWheelAngle

unsubscribeSteeringWheelAngle(): void

Unsubscribes from steering wheel angle change events.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.STEERINGWHEEL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022650000 | IPC failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  coreManager.unsubscribeSteeringWheelAngle();
  hilog.info(0x0000, 'testTag', 'unsubscribeSteeringWheelAngle success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `unsubscribeSteeringWheelAngle error, error code: ${e}`);
}
```

#### getAcceleratorPedalPosition

getAcceleratorPedalPosition(): Promise<number>

Obtains the accelerator pedal position. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.ACCELERATOR_PEDAL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the accelerator pedal position. The value is an integer ranging from 0 to 100. The value **0** indicates that the pedal is not pressed, and the value **100** indicates that the pedal is fully pressed. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let position: number = await coreManager.getAcceleratorPedalPosition();
  hilog.info(0x0000, 'testTag', `getAcceleratorPedalPosition: ${position}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `getAcceleratorPedalPosition error, error code: ${e}`);
}
```

#### subscribeAcceleratorPedalPosition

subscribeAcceleratorPedalPosition(callback: IntegerCallback): void

Subscribes to accelerator pedal position change events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.ACCELERATOR_PEDAL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [IntegerCallback](#integercallback) | Yes | Callback for pedal position changes. In the same app process, only one subscription callback is allowed for the same signal. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

After the subscription, call [unsubscribeAcceleratorPedalPosition](#unsubscribeacceleratorpedalposition)**()** to cancel the subscription when the listener is no longer needed. Otherwise, the callback object cannot be released, causing memory leaks.

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  const pedalCallback: carControl.IntegerCallback = {
    onIntegerChangeSignal: (value: number) => {
      hilog.info(0x0000, 'testTag', `accelerator pedal position changed: ${value}`);
    },
    onIntegerErrorSignal: (errorCode: number) => {
      hilog.error(0x0000, 'testTag', `accelerator pedal position change error, error code: ${errorCode}`);
    }
  };
  coreManager.subscribeAcceleratorPedalPosition(pedalCallback);
  hilog.info(0x0000, 'testTag', 'subscribeAcceleratorPedalPosition success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `subscribeAcceleratorPedalPosition error, error code: ${e}`);
}
```

#### unsubscribeAcceleratorPedalPosition

unsubscribeAcceleratorPedalPosition(): void

Unsubscribes from accelerator pedal position change events.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.ACCELERATOR_PEDAL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022650000 | IPC failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  coreManager.unsubscribeAcceleratorPedalPosition();
  hilog.info(0x0000, 'testTag', 'unsubscribeAcceleratorPedalPosition success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `unsubscribeAcceleratorPedalPosition error, error code: ${e}`);
}
```

#### getBrakePedalPosition

getBrakePedalPosition(): Promise<number>

Obtains the brake pedal position. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.BRAKE_PEDAL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the brake pedal position. The value is an integer ranging from 0 to 100. The value **0** indicates that the pedal is not pressed, and the value **100** indicates that the pedal is fully pressed. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let position: number = await coreManager.getBrakePedalPosition();
  hilog.info(0x0000, 'testTag', `getBrakePedalPosition: ${position}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `getBrakePedalPosition error, error code: ${e}`);
}
```

#### subscribeBrakePedalPosition

subscribeBrakePedalPosition(callback: IntegerCallback): void

Subscribes to brake pedal position change events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.BRAKE_PEDAL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [IntegerCallback](#integercallback) | Yes | Callback for pedal position changes. In the same app process, only one subscription callback is allowed for the same signal. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

After the subscription, call [unsubscribeBrakePedalPosition](#unsubscribebrakepedalposition)**()** to cancel the subscription when the listener is no longer needed. Otherwise, the callback object cannot be released, causing memory leaks.

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  const pedalCallback: carControl.IntegerCallback = {
    onIntegerChangeSignal: (value: number) => {
      hilog.info(0x0000, 'testTag', `brake pedal position changed: ${value}`);
    },
    onIntegerErrorSignal: (errorCode: number) => {
      hilog.error(0x0000, 'testTag', `brake pedal position change error, error code: ${errorCode}`);
    }
  };
  coreManager.subscribeBrakePedalPosition(pedalCallback);
  hilog.info(0x0000, 'testTag', 'subscribeBrakePedalPosition success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `subscribeBrakePedalPosition error, error code: ${e}`);
}
```

#### unsubscribeBrakePedalPosition

unsubscribeBrakePedalPosition(): void

Unsubscribes from brake pedal position change events.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.BRAKE_PEDAL_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022650000 | IPC failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  coreManager.unsubscribeBrakePedalPosition();
  hilog.info(0x0000, 'testTag', 'unsubscribeBrakePedalPosition success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `unsubscribeBrakePedalPosition error, error code: ${e}`);
}
```

#### getFuelLevel

getFuelLevel(): Promise<number>

Obtains the remaining fuel level. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.DRIVE_INFORMATION_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the remaining fuel level, in percentage. The value is an integer ranging from 0 to 100. The value **0** indicates that the fuel tank is empty, and the value **100** indicates that the fuel tank is full. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022650000 | IPC failed. |
| 1022660000 | HAL error. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  let level: number = await coreManager.getFuelLevel();
  hilog.info(0x0000, 'testTag', `getFuelLevel: ${level}`);
} catch (e) {
  hilog.error(0x0000, 'testTag', `getFuelLevel error, error code: ${e}`);
}
```

#### subscribeFuelLevel

subscribeFuelLevel(callback: IntegerCallback): void

Subscribes to remaining fuel level change events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.DRIVE_INFORMATION_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [IntegerCallback](#integercallback) | Yes | Fuel level change callback. In the same app process, only one subscription callback is allowed for the same signal. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

After the subscription, call [unsubscribeFuelLevel](#unsubscribefuellevel)**()** to cancel the subscription when the listener is no longer needed. Otherwise, the callback object cannot be released, causing memory leaks.

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  const fuelCallback: carControl.IntegerCallback = {
    onIntegerChangeSignal: (value: number) => {
      hilog.info(0x0000, 'testTag', `fuel level changed: ${value}`);
    },
    onIntegerErrorSignal: (errorCode: number) => {
      hilog.error(0x0000, 'testTag', `fuel level change error, error code: ${errorCode}`);
    }
  };
  coreManager.subscribeFuelLevel(fuelCallback);
  hilog.info(0x0000, 'testTag', 'subscribeFuelLevel success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `subscribeFuelLevel error, error code: ${e}`);
}
```

#### unsubscribeFuelLevel

unsubscribeFuelLevel(): void

Unsubscribes from remaining fuel level change events.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.DRIVE_INFORMATION_INFO

**System capability:** SystemCapability.CarService.CarControl

**Device behavior differences:** This API can be properly called on some cars. On devices that do not support this API, error code 1022620000 is returned.

**Since:** 26.0.1

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1022620000 | Signal operation failed. |
| 1022630000 | Signal subscription failed. |
| 1022650000 | IPC failed. |
| 1022680000 | Function module error. |
| 1022690000 | Service error. |

**Example:**

```
try {
  let coreManager: carControl.CoreManager = carControl.getCoreManager();
  coreManager.unsubscribeFuelLevel();
  hilog.info(0x0000, 'testTag', 'unsubscribeFuelLevel success!');
} catch (e) {
  hilog.error(0x0000, 'testTag', `unsubscribeFuelLevel error, error code: ${e}`);
}
```

#### Partition

Enumerates ambient light partitions.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| CEILING | 0 | Ceiling area. |
| HIGH | 1 | High area. |
| MID | 2 | Medium area. |
| LOW | 3 | Low area. |

#### RgbColor

RGB color, which is used for stepless color adjustment.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| red | number | No | No | Red channel. A larger value indicates a stronger red component. (**0** indicates no red and **255** indicates full red.) The value must be an integer ranging from 0 to 255. |
| green | number | No | No | Green channel. A larger value indicates a stronger green component. (**0** indicates no green and **255** indicates full green.) The value must be an integer ranging from 0 to 255. |
| blue | number | No | No | Blue channel. A larger value indicates a stronger blue component. (**0** indicates no blue and **255** indicates full blue.) The value must be an integer ranging from 0 to 255. |

#### ColorCallback

Partition color change callback.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

#### onColorChangeSignal

onColorChangeSignal(color: RgbColor): void

Callback for reporting normal color signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [RgbColor](#rgbcolor) | Yes | Current color of the partition. |

#### onErrorSignal

onErrorSignal(errorCode: number): void

Callback for reporting abnormal signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| errorCode | number | Yes | Error code. The options are as follows: **1022610000**: Parameter verification failed. **1022620000**: Signal operation failed. **1022630000**: Signal subscription failed. **1022650000**: IPC failed. **1022660000**: HAL error. **1022670000**: TLV encoding or decoding failed. **1022680000**: Function module error. **1022690000**: Service error. |

#### IntegerCallback

Integer signal callback API.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

#### onIntegerChangeSignal

onIntegerChangeSignal(value: number): void

Callback for reporting normal signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Integer signal value. |

#### onIntegerErrorSignal

onIntegerErrorSignal(errorCode: number): void

Callback for reporting abnormal signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| errorCode | number | Yes | Error code. The options are as follows: **1022610000**: Parameter verification failed. **1022620000**: Signal operation failed. **1022630000**: Signal subscription failed. **1022650000**: IPC failed. **1022660000**: HAL error. **1022680000**: Function module error. **1022690000**: Service error. |

#### FloatCallback

Float signal callback API.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

#### onFloatChangeSignal

onFloatChangeSignal(value: number): void

Callback for reporting normal signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Floating-point signal value. |

#### onFloatErrorSignal

onFloatErrorSignal(errorCode: number): void

Callback for reporting abnormal signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| errorCode | number | Yes | Error code. The options are as follows: **1022610000**: Parameter verification failed. **1022620000**: Signal operation failed. **1022630000**: Signal subscription failed. **1022650000**: IPC failed. **1022660000**: HAL error. **1022680000**: Function module error. **1022690000**: Service error. |

#### BytesCallback

Byte signal callback API.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

#### onBytesChangeSignal

onBytesChangeSignal(value: Uint8Array): void

Callback for reporting normal signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | Uint8Array | Yes | Byte signal value. |

#### onBytesErrorSignal

onBytesErrorSignal(errorCode: number): void

Callback for reporting abnormal signals.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.CarControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| errorCode | number | Yes | Error code. The options are as follows: **1022610000**: Parameter verification failed. **1022620000**: Signal operation failed. **1022630000**: Signal subscription failed. **1022650000**: IPC failed. **1022660000**: HAL error. **1022670000**: TLV encoding or decoding failed. **1022680000**: Function module error. **1022690000**: Service error. |
