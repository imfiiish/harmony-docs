---
title: "game_pad.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-h
fileName: capi-game-pad-h
lang: en
section: "Guides and API references > API references > Application Services > Game Controller Kit > C API > Header Files"
updated: "2026-12-02 11:55:15"
---
# game_pad.h

#### Overview

Defines APIs for gamepads.

**File to include:** <GameControllerKit/game_pad.h>

**Library:** libohgame_controller.z.so

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Related module:** [GameController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [GameController_ErrorCode OH_GamePad_LeftShoulder_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_leftshoulder_registerbuttoninputmonitor) | Registers a callback for Left Shoulder button events. |
| [GameController_ErrorCode OH_GamePad_LeftShoulder_UnregisterButtonInputMonitor(void)](#oh_gamepad_leftshoulder_unregisterbuttoninputmonitor) | Unregisters the callback for Left Shoulder button events. |
| [GameController_ErrorCode OH_GamePad_RightShoulder_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_rightshoulder_registerbuttoninputmonitor) | Registers a callback for Right Shoulder button events. |
| [GameController_ErrorCode OH_GamePad_RightShoulder_UnregisterButtonInputMonitor(void)](#oh_gamepad_rightshoulder_unregisterbuttoninputmonitor) | Unregisters the callback for Right Shoulder button events. |
| [GameController_ErrorCode OH_GamePad_LeftTrigger_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_lefttrigger_registerbuttoninputmonitor) | Registers a callback for Left Trigger button events. |
| [GameController_ErrorCode OH_GamePad_LeftTrigger_UnregisterButtonInputMonitor(void)](#oh_gamepad_lefttrigger_unregisterbuttoninputmonitor) | Unregisters the callback for Left Trigger button events. |
| [GameController_ErrorCode OH_GamePad_LeftTrigger_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)](#oh_gamepad_lefttrigger_registeraxisinputmonitor) | Registers a callback for Left Trigger axis events. |
| [GameController_ErrorCode OH_GamePad_LeftTrigger_UnregisterAxisInputMonitor(void)](#oh_gamepad_lefttrigger_unregisteraxisinputmonitor) | Unregisters the callback for Left Trigger axis events. |
| [GameController_ErrorCode OH_GamePad_RightTrigger_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_righttrigger_registerbuttoninputmonitor) | Registers a callback for Right Trigger button events. |
| [GameController_ErrorCode OH_GamePad_RightTrigger_UnregisterButtonInputMonitor(void)](#oh_gamepad_righttrigger_unregisterbuttoninputmonitor) | Unregisters the callback for Right Trigger button events. |
| [GameController_ErrorCode OH_GamePad_RightTrigger_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)](#oh_gamepad_righttrigger_registeraxisinputmonitor) | Registers a callback for Right Trigger axis events. |
| [GameController_ErrorCode OH_GamePad_RightTrigger_UnregisterAxisInputMonitor(void)](#oh_gamepad_righttrigger_unregisteraxisinputmonitor) | Unregisters the callback for Right Trigger axis events. |
| [GameController_ErrorCode OH_GamePad_ButtonMenu_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttonmenu_registerbuttoninputmonitor) | Registers a callback for Menu button events. |
| [GameController_ErrorCode OH_GamePad_ButtonMenu_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttonmenu_unregisterbuttoninputmonitor) | Unregisters the callback for Menu button events. |
| [GameController_ErrorCode OH_GamePad_ButtonHome_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttonhome_registerbuttoninputmonitor) | Registers a callback for Home button events. |
| [GameController_ErrorCode OH_GamePad_ButtonHome_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttonhome_unregisterbuttoninputmonitor) | Unregisters the callback for Home button events. |
| [GameController_ErrorCode OH_GamePad_ButtonA_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttona_registerbuttoninputmonitor) | Registers a callback for A button events. |
| [GameController_ErrorCode OH_GamePad_ButtonA_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttona_unregisterbuttoninputmonitor) | Unregisters the callback for A button events. |
| [GameController_ErrorCode OH_GamePad_ButtonB_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttonb_registerbuttoninputmonitor) | Registers a callback for B button events. |
| [GameController_ErrorCode OH_GamePad_ButtonB_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttonb_unregisterbuttoninputmonitor) | Unregisters the callback for B button events. |
| [GameController_ErrorCode OH_GamePad_ButtonX_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttonx_registerbuttoninputmonitor) | Registers a callback for X button events. |
| [GameController_ErrorCode OH_GamePad_ButtonX_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttonx_unregisterbuttoninputmonitor) | Unregisters the callback for X button events. |
| [GameController_ErrorCode OH_GamePad_ButtonY_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttony_registerbuttoninputmonitor) | Registers a callback for Y button events. |
| [GameController_ErrorCode OH_GamePad_ButtonY_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttony_unregisterbuttoninputmonitor) | Unregisters the callback for Y button events. |
| [GameController_ErrorCode OH_GamePad_ButtonC_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttonc_registerbuttoninputmonitor) | Registers a callback for C button events. |
| [GameController_ErrorCode OH_GamePad_ButtonC_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttonc_unregisterbuttoninputmonitor) | Unregisters the callback for C button events. |
| [GameController_ErrorCode OH_GamePad_ButtonNonstandard_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_buttonnonstandard_registerbuttoninputmonitor) | Registers a callback for listening to non-standard key events. |
| [GameController_ErrorCode OH_GamePad_ButtonNonstandard_UnregisterButtonInputMonitor(void)](#oh_gamepad_buttonnonstandard_unregisterbuttoninputmonitor) | Unregisters the callback for listening to non-standard key events. |
| [GameController_ErrorCode OH_GamePad_Dpad_LeftButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_dpad_leftbutton_registerbuttoninputmonitor) | Registers a callback for D-pad Left button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_LeftButton_UnregisterButtonInputMonitor(void)](#oh_gamepad_dpad_leftbutton_unregisterbuttoninputmonitor) | Unregisters the callback for D-pad Left button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_RightButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_dpad_rightbutton_registerbuttoninputmonitor) | Registers a callback for D-pad Right button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_RightButton_UnregisterButtonInputMonitor(void)](#oh_gamepad_dpad_rightbutton_unregisterbuttoninputmonitor) | Unregisters the callback for D-pad Right button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_UpButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_dpad_upbutton_registerbuttoninputmonitor) | Registers a callback for D-pad Up button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_UpButton_UnregisterButtonInputMonitor(void)](#oh_gamepad_dpad_upbutton_unregisterbuttoninputmonitor) | Unregisters the callback for D-pad Up button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_DownButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_dpad_downbutton_registerbuttoninputmonitor) | Registers a callback for D-pad Down button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_DownButton_UnregisterButtonInputMonitor(void)](#oh_gamepad_dpad_downbutton_unregisterbuttoninputmonitor) | Unregisters the callback for D-pad Down button events. |
| [GameController_ErrorCode OH_GamePad_Dpad_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)](#oh_gamepad_dpad_registeraxisinputmonitor) | Registers a callback for D-pad axis events. |
| [GameController_ErrorCode OH_GamePad_Dpad_UnregisterAxisInputMonitor(void)](#oh_gamepad_dpad_unregisteraxisinputmonitor) | Unregisters the callback for D-pad axis events. |
| [GameController_ErrorCode OH_GamePad_LeftThumbstick_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_leftthumbstick_registerbuttoninputmonitor) | Registers a callback for Left Thumbstick button events. |
| [GameController_ErrorCode OH_GamePad_LeftThumbstick_UnregisterButtonInputMonitor(void)](#oh_gamepad_leftthumbstick_unregisterbuttoninputmonitor) | Unregisters the callback for Left Thumbstick button events. |
| [GameController_ErrorCode OH_GamePad_LeftThumbstick_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)](#oh_gamepad_leftthumbstick_registeraxisinputmonitor) | Registers a callback for Left Thumbstick axis events. |
| [GameController_ErrorCode OH_GamePad_LeftThumbstick_UnregisterAxisInputMonitor(void)](#oh_gamepad_leftthumbstick_unregisteraxisinputmonitor) | Unregisters the callback for Left Thumbstick axis events. |
| [GameController_ErrorCode OH_GamePad_RightThumbstick_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)](#oh_gamepad_rightthumbstick_registerbuttoninputmonitor) | Registers a callback for Right Thumbstick button events. |
| [GameController_ErrorCode OH_GamePad_RightThumbstick_UnregisterButtonInputMonitor(void)](#oh_gamepad_rightthumbstick_unregisterbuttoninputmonitor) | Unregisters the callback for Right Thumbstick button events. |
| [GameController_ErrorCode OH_GamePad_RightThumbstick_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)](#oh_gamepad_rightthumbstick_registeraxisinputmonitor) | Registers a callback for Right Thumbstick axis events. |
| [GameController_ErrorCode OH_GamePad_RightThumbstick_UnregisterAxisInputMonitor(void)](#oh_gamepad_rightthumbstick_unregisteraxisinputmonitor) | Unregisters the callback for Right Thumbstick axis events. |

#### Function Description

#### OH_GamePad_LeftShoulder_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftShoulder_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Left Shoulder button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftShoulder_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftShoulder_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Left Shoulder button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightShoulder_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightShoulder_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Right Shoulder button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightShoulder_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightShoulder_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Right Shoulder button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftTrigger_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftTrigger_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Left Trigger button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftTrigger_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftTrigger_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Left Trigger button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftTrigger_RegisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftTrigger_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Left Trigger axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback) inputMonitorCallback | Callback function [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode): The execution is successful.[GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode): The parameter **inputMonitorCallback** is null. |

#### OH_GamePad_LeftTrigger_UnregisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftTrigger_UnregisterAxisInputMonitor(void)
```

**Description**

Unregisters the callback for Left Trigger axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightTrigger_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightTrigger_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Right Trigger button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode): The execution is successful.[GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode): The parameter **inputMonitorCallback** is null. |

#### OH_GamePad_RightTrigger_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightTrigger_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Right Trigger button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightTrigger_RegisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightTrigger_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Right Trigger axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback) inputMonitorCallback | Callback function [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightTrigger_UnregisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightTrigger_UnregisterAxisInputMonitor(void)
```

**Description**

Unregisters the callback for Right Trigger axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonMenu_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonMenu_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Menu button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonMenu_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonMenu_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Menu button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonHome_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonHome_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Home button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonHome_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonHome_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Home button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonA_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonA_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for A button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonA_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonA_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for A button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonB_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonB_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for B button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonB_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonB_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for B button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonX_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonX_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for X button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonX_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonX_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for X button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonY_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonY_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Y button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonY_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonY_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Y button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonC_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonC_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for C button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonC_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonC_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for C button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Returns:**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonNonstandard_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonNonstandard_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for listening to non-standard key events.

**System capability:** SystemCapability.Game.GameController

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | Returns [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) if executed successfully.Returns [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) if the inputMonitorCallback parameter is null. |

#### OH_GamePad_ButtonNonstandard_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_ButtonNonstandard_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for listening to non-standard key events.

**System capability:** SystemCapability.Game.GameController

**Since:** 26.0.1

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_LeftButton_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_LeftButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for D-pad Left button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_LeftButton_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_LeftButton_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for D-pad Left button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_RightButton_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_RightButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for D-pad Right button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_RightButton_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_RightButton_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for D-pad Right button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_UpButton_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_UpButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for D-pad Up button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_UpButton_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_UpButton_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for D-pad Up button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_DownButton_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_DownButton_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for D-pad Down button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_DownButton_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_DownButton_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for D-pad Down button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_RegisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for D-pad axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback) inputMonitorCallback | Callback function [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_Dpad_UnregisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_Dpad_UnregisterAxisInputMonitor(void)
```

**Description**

Unregisters the callback for D-pad axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftThumbstick_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftThumbstick_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Left Thumbstick button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftThumbstick_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftThumbstick_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Left Thumbstick button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftThumbstick_RegisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftThumbstick_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Left Thumbstick axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback) inputMonitorCallback | Callback function [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_LeftThumbstick_UnregisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_LeftThumbstick_UnregisterAxisInputMonitor(void)
```

**Description**

Unregisters the callback for Left Thumbstick axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightThumbstick_RegisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightThumbstick_RegisterButtonInputMonitor(GamePad_ButtonInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Right Thumbstick button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback) inputMonitorCallback | Callback function [GamePad_ButtonInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_buttoninputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightThumbstick_UnregisterButtonInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightThumbstick_UnregisterButtonInputMonitor(void)
```

**Description**

Unregisters the callback for Right Thumbstick button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightThumbstick_RegisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightThumbstick_RegisterAxisInputMonitor(GamePad_AxisInputMonitorCallback inputMonitorCallback)
```

**Description**

Registers a callback for Right Thumbstick axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback) inputMonitorCallback | Callback function [GamePad_AxisInputMonitorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axisinputmonitorcallback), which cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **inputMonitorCallback** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_RightThumbstick_UnregisterAxisInputMonitor()

```
GameController_ErrorCode OH_GamePad_RightThumbstick_UnregisterAxisInputMonitor(void)
```

**Description**

Unregisters the callback for Right Thumbstick axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |
