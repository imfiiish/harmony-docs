---
title: "game_device.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-h
fileName: capi-game-device-h
lang: en
section: "Guides and API references > API references > Application Services > Game Controller Kit > C API > Header Files"
updated: "2026-12-02 11:55:11"
---
# game_device.h

#### Overview

Defines APIs for game devices.

**File to include:** <GameControllerKit/game_device.h>

**Library:** libohgame_controller.z.so

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Related module:** [GameController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos) | GameDevice_AllDeviceInfos | Defines the result returned by [OH_GameDevice_GetAllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-h#oh_gamedevice_getalldeviceinfos). |

#### Functions

| Name | Description |
| --- | --- |
| [GameController_ErrorCode OH_GameDevice_GetAllDeviceInfos(GameDevice_AllDeviceInfos** allDeviceInfos)](#oh_gamedevice_getalldeviceinfos) | Obtains information about all online devices. |
| [GameController_ErrorCode OH_GameDevice_RegisterDeviceMonitor(GameDevice_DeviceMonitorCallback deviceMonitorCallback)](#oh_gamedevice_registerdevicemonitor) | Registers a callback for device status change events. |
| [GameController_ErrorCode OH_GameDevice_UnregisterDeviceMonitor(void)](#oh_gamedevice_unregisterdevicemonitor) | Unregisters a callback for device status change events. |
| [GameController_ErrorCode OH_GameDevice_DestroyAllDeviceInfos(GameDevice_AllDeviceInfos** allDeviceInfos)](#oh_gamedevice_destroyalldeviceinfos) | Destroys all device information instances. |
| [GameController_ErrorCode OH_GameDevice_AllDeviceInfos_GetCount(const struct GameDevice_AllDeviceInfos* allDeviceInfos, int32_t* count)](#oh_gamedevice_alldeviceinfos_getcount) | Obtains the number of devices. |
| [GameController_ErrorCode OH_GameDevice_AllDeviceInfos_GetDeviceInfo(const struct GameDevice_AllDeviceInfos* allDeviceInfos, const int32_t index, GameDevice_DeviceInfo** deviceInfo)](#oh_gamedevice_alldeviceinfos_getdeviceinfo) | Obtains the device information at the specified index. |

#### Function Description

#### OH_GameDevice_GetAllDeviceInfos()

```
GameController_ErrorCode OH_GameDevice_GetAllDeviceInfos(GameDevice_AllDeviceInfos** allDeviceInfos)
```

**Description**

Obtains information about all online devices.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos)** allDeviceInfos | Output parameter. Double pointer to the [GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos) instance. The pointer cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **allDeviceInfos** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If querying all device information in multimodal input fails, [GAME_CONTROLLER_MULTIMODAL_INPUT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_RegisterDeviceMonitor()

```
GameController_ErrorCode OH_GameDevice_RegisterDeviceMonitor(GameDevice_DeviceMonitorCallback deviceMonitorCallback)
```

**Description**

Registers a callback for device status change events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GameDevice_DeviceMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-event-h#gamedevice_devicemonitorcallback) deviceMonitorCallback | Callback function [GameDevice_DeviceMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-device-event-h#gamedevice_devicemonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **deviceMonitorCallback** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_UnregisterDeviceMonitor()

```
GameController_ErrorCode OH_GameDevice_UnregisterDeviceMonitor(void)
```

**Description**

Unregisters the callback for device status change events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_DestroyAllDeviceInfos()

```
GameController_ErrorCode OH_GameDevice_DestroyAllDeviceInfos(GameDevice_AllDeviceInfos** allDeviceInfos)
```

**Description**

Destroys all device information instances.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos)** allDeviceInfos | Double pointer to the [GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos) instance. The pointer cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **allDeviceInfos** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_AllDeviceInfos_GetCount()

```
GameController_ErrorCode OH_GameDevice_AllDeviceInfos_GetCount(const struct GameDevice_AllDeviceInfos* allDeviceInfos, int32_t* count)
```

**Description**

Obtains the number of devices.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos)* allDeviceInfos | Pointer to the [GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos) instance. The pointer cannot be null. |
| int32_t* count | Output parameter. Number of devices. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **allDeviceInfos** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GameDevice_AllDeviceInfos_GetDeviceInfo()

```
GameController_ErrorCode OH_GameDevice_AllDeviceInfos_GetDeviceInfo(const struct GameDevice_AllDeviceInfos* allDeviceInfos, const int32_t index, GameDevice_DeviceInfo** deviceInfo)
```

**Description**

Obtains the device information at the specified index.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos)* allDeviceInfos | Pointer to the [GameDevice_AllDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-alldeviceinfos) instance. The pointer cannot be null. |
| const int32_t index | Index of the device. |
| [GameDevice_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamedevice-deviceinfo)** deviceInfo | Output parameter. Double pointer to the device information. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **allDeviceInfos** is null, or **index** is less than 0 or greater than or equal to the total number of devices, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |
