---
title: "game_device_event.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-event-h
fileName: capi-game-device-event-h
lang: en
section: "Guides and API references > API references > Application Services > Game Controller Kit > C API > Header Files"
updated: "2026-12-02 11:55:13"
---
# game_device_event.h

#### Overview

Defines APIs for game device events.

**File to include:** <GameControllerKit/game_device_event.h>

**Library:** libohgame_controller.z.so

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Related module:** [GameController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) | GameDevice_DeviceInfo | Defines the device information. |
| [GameDevice_DeviceEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceevent) | GameDevice_DeviceEvent | Defines device status change events. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [GameDevice_StatusChangedType](#gamedevice_statuschangedtype) | GameDevice_StatusChangedType | Defines status change types of devices. |
| [GameDevice_DeviceType](#gamedevice_devicetype) | GameDevice_DeviceType | Defines device types. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void(*GameDevice_DeviceMonitorCallback)(const struct GameDevice_DeviceEvent* deviceEvent)](#gamedevice_devicemonitorcallback) | GameDevice_DeviceMonitorCallback | Defines the callback function used in [OH_GameDevice_RegisterDeviceMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-h#oh_gamedevice_registerdevicemonitor). The callback function is triggered when the device goes online or offline. |
| [GameController_ErrorCode OH_GameDevice_DeviceEvent_GetChangedType(const struct GameDevice_DeviceEvent* deviceEvent, GameDevice_StatusChangedType* statusChangedType)](#oh_gamedevice_deviceevent_getchangedtype) | - | Obtains the status change type from a device status change event. |
| [GameController_ErrorCode OH_GameDevice_DeviceEvent_GetDeviceInfo(const struct GameDevice_DeviceEvent* deviceEvent, GameDevice_DeviceInfo** deviceInfo)](#oh_gamedevice_deviceevent_getdeviceinfo) | - | Obtains the device information from a device status change event. |
| [GameController_ErrorCode OH_GameDevice_DestroyDeviceInfo(GameDevice_DeviceInfo** deviceInfo)](#oh_gamedevice_destroydeviceinfo) | - | Destroys a device information instance. |
| [GameController_ErrorCode OH_GameDevice_DeviceInfo_GetDeviceId(const struct GameDevice_DeviceInfo* deviceInfo, char** deviceId)](#oh_gamedevice_deviceinfo_getdeviceid) | - | Obtains the device ID from the device information. |
| [GameController_ErrorCode OH_GameDevice_DeviceInfo_GetName(const struct GameDevice_DeviceInfo* deviceInfo, char** name)](#oh_gamedevice_deviceinfo_getname) | - | Obtains the device name from the device information. |
| [GameController_ErrorCode OH_GameDevice_DeviceInfo_GetProduct(const struct GameDevice_DeviceInfo* deviceInfo, int32_t* product)](#oh_gamedevice_deviceinfo_getproduct) | - | Obtains the product information from the device information. |
| [GameController_ErrorCode OH_GameDevice_DeviceInfo_GetVendor(const struct GameDevice_DeviceInfo* deviceInfo, int32_t* vendor)](#oh_gamedevice_deviceinfo_getvendor) | - | Obtains the vendor information from the device information. |
| [GameController_ErrorCode OH_GameDevice_DeviceInfo_GetVersion(const struct GameDevice_DeviceInfo* deviceInfo, int32_t* version)](#oh_gamedevice_deviceinfo_getversion) | - | Obtains the version information from the device information. |
| [GameController_ErrorCode OH_GameDevice_DeviceInfo_GetPhysicalAddress(const struct GameDevice_DeviceInfo* deviceInfo, char** physicalAddress)](#oh_gamedevice_deviceinfo_getphysicaladdress) | - | Obtains the physical address from the device information. |
| [GameController_ErrorCode OH_GameDevice_DeviceInfo_GetDeviceType(const struct GameDevice_DeviceInfo* deviceInfo, GameDevice_DeviceType* deviceType)](#oh_gamedevice_deviceinfo_getdevicetype) | - | Obtains the device type from the device information. |

#### Enum Description

#### GameDevice_StatusChangedType

```
enum GameDevice_StatusChangedType
```

**Description**

Defines status change types of devices.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

| Value | Description |
| --- | --- |
| OFFLINE = 0 | The device is offline. **Since:** 21 |
| ONLINE = 1 | The device is online. **Since:** 21 |

#### GameDevice_DeviceType

```
enum GameDevice_DeviceType
```

**Description**

Defines device types.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

| Value | Description |
| --- | --- |
| UNKNOWN = 0 | Unknown. **Since:** 21 |
| GAME_PAD = 1 | Gamepad. **Since:** 21 |

#### Function Description

#### GameDevice_DeviceMonitorCallback()

```
typedef void(*GameDevice_DeviceMonitorCallback)(const struct GameDevice_DeviceEvent* deviceEvent)
```

**Description**

Defines the callback function used in [OH_GameDevice_RegisterDeviceMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-h#oh_gamedevice_registerdevicemonitor). Called when the device goes online or offline.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| const struct GameDevice_DeviceEvent* deviceEvent | Input parameter, indicating a device status change event [GameDevice_DeviceEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceevent). |

#### OH_GameDevice_DeviceEvent_GetChangedType()

```
GameController_ErrorCode OH_GameDevice_DeviceEvent_GetChangedType(const struct GameDevice_DeviceEvent* deviceEvent, GameDevice_StatusChangedType* statusChangedType)
```

**Description**

Obtains the status change type from a device status change event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceevent)* deviceEvent | Pointer to the [GameDevice_DeviceEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceevent) instance. The pointer cannot be null. |
| [GameDevice_StatusChangedType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-event-h#gamedevice_statuschangedtype)* statusChangedType | Output parameter. Device status change type. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **deviceEvent** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceEvent_GetDeviceInfo()

```
GameController_ErrorCode OH_GameDevice_DeviceEvent_GetDeviceInfo(const struct GameDevice_DeviceEvent* deviceEvent, GameDevice_DeviceInfo** deviceInfo)
```

**Description**

Obtains the device information from a device status change event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceevent)* deviceEvent | Pointer to the [GameDevice_DeviceEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceevent) instance. The pointer cannot be null. |
| [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)** deviceInfo | Output parameter. Double pointer to the device information. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **deviceEvent** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DestroyDeviceInfo()

```
GameController_ErrorCode OH_GameDevice_DestroyDeviceInfo(GameDevice_DeviceInfo** deviceInfo)
```

**Description**

Destroys a device information instance.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)** deviceInfo | Double pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **deviceInfo** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceInfo_GetDeviceId()

```
GameController_ErrorCode OH_GameDevice_DeviceInfo_GetDeviceId(const struct GameDevice_DeviceInfo* deviceInfo, char** deviceId)
```

**Description**

Obtains the device ID from the device information.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)* deviceInfo | Pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |
| char** deviceId | Output parameter. Double pointer to the device ID. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **deviceInfo** or **deviceId** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the device memory is insufficient, [GAME_CONTROLLER_NO_MEMORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceInfo_GetName()

```
GameController_ErrorCode OH_GameDevice_DeviceInfo_GetName(const struct GameDevice_DeviceInfo* deviceInfo, char** name)
```

**Description**

Obtains the device name from the device information.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)* deviceInfo | Pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |
| char** name | Output parameter. Double pointer to the device name. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **deviceInfo** or **name** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the device memory is insufficient, [GAME_CONTROLLER_NO_MEMORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceInfo_GetProduct()

```
GameController_ErrorCode OH_GameDevice_DeviceInfo_GetProduct(const struct GameDevice_DeviceInfo* deviceInfo, int32_t* product)
```

**Description**

Obtains the product information from the device information.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)* deviceInfo | Pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |
| int32_t* product | Output parameter. Product information. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **deviceInfo** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceInfo_GetVendor()

```
GameController_ErrorCode OH_GameDevice_DeviceInfo_GetVendor(const struct GameDevice_DeviceInfo* deviceInfo, int32_t* vendor)
```

**Description**

Obtains the vendor information from the device information.

**System capability:** SystemCapability.Game.GameController

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)* deviceInfo | [in] Pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |
| int32_t* vendor | [out] Output parameter. Vendor information. |

**Return value**

| Type | Description |
| --- | --- |
| GameController_ErrorCode | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **deviceInfo** or **vendor** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceInfo_GetVersion()

```
GameController_ErrorCode OH_GameDevice_DeviceInfo_GetVersion(const struct GameDevice_DeviceInfo* deviceInfo, int32_t* version)
```

**Description**

Obtains the version information from the device information.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)* deviceInfo | Pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |
| int32_t* version | Output parameter. Version information. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **deviceInfo** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceInfo_GetPhysicalAddress()

```
GameController_ErrorCode OH_GameDevice_DeviceInfo_GetPhysicalAddress(const struct GameDevice_DeviceInfo* deviceInfo, char** physicalAddress)
```

**Description**

Obtains the physical address from the device information.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)* deviceInfo | Pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |
| char** physicalAddress | Output parameter. Double pointer to the physical address. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **deviceInfo** or **physicalAddress** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the device memory is insufficient, [GAME_CONTROLLER_NO_MEMORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DeviceInfo_GetDeviceType()

```
GameController_ErrorCode OH_GameDevice_DeviceInfo_GetDeviceType(const struct GameDevice_DeviceInfo* deviceInfo, GameDevice_DeviceType* deviceType)
```

**Description**

Obtains the device type from the device information.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)* deviceInfo | Pointer to the [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo) instance. The pointer cannot be null. |
| [GameDevice_DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-event-h#gamedevice_devicetype)* deviceType | Output parameter. Device type. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **deviceInfo** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |
