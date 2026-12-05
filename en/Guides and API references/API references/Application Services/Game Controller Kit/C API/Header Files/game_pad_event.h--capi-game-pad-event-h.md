---
title: "game_pad_event.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h
fileName: capi-game-pad-event-h
lang: en
section: "Guides and API references > API references > Application Services > Game Controller Kit > C API > Header Files"
updated: "2026-12-02 11:55:15"
---
# game_pad_event.h

#### Overview

Defines APIs for gamepad events.

**File to include:** <GameControllerKit/game_pad_event.h>

**Library:** libohgame_controller.z.so

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Related module:** [GameController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) | GamePad_ButtonEvent | Defines gamepad button events. |
| [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) | GamePad_AxisEvent | Defines gamepad axis events. |
| [GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton) | GamePad_PressedButton | Defines pressed buttons. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [GamePad_AxisSourceType](#gamepad_axissourcetype) | GamePad_AxisSourceType | Defines source types of gamepad axis events. |
| [GamePad_Button_ActionType](#gamepad_button_actiontype) | GamePad_Button_ActionType | Defines action types of gamepad button events. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void(*GamePad_ButtonInputMonitorCallback)(const struct GamePad_ButtonEvent* buttonEvent)](#gamepad_buttoninputmonitorcallback) | GamePad_ButtonInputMonitorCallback | Defines the callback function used by the button event listener registration API. The callback is triggered when a player presses a button. |
| [typedef void(*GamePad_AxisInputMonitorCallback)(const struct GamePad_AxisEvent* axisEvent)](#gamepad_axisinputmonitorcallback) | GamePad_AxisInputMonitorCallback | Defines the callback function used by the axis event listener registration API. The callback is triggered when a player operates a joystick. |
| [GameController_ErrorCode OH_GamePad_ButtonEvent_GetDeviceId(const struct GamePad_ButtonEvent* buttonEvent, char** deviceId)](#oh_gamepad_buttonevent_getdeviceid) | - | Obtains the device ID from a button event. |
| [GameController_ErrorCode OH_GamePad_ButtonEvent_GetButtonAction(const struct GamePad_ButtonEvent* buttonEvent, GamePad_Button_ActionType* actionType)](#oh_gamepad_buttonevent_getbuttonaction) | - | Obtains the button action type from a button event. |
| [GameController_ErrorCode OH_GamePad_ButtonEvent_GetButtonCode(const struct GamePad_ButtonEvent* buttonEvent, int32_t* code)](#oh_gamepad_buttonevent_getbuttoncode) | - | Obtains the button code from a button event. |
| [GameController_ErrorCode OH_GamePad_ButtonEvent_GetButtonCodeName(const struct GamePad_ButtonEvent* buttonEvent, char** codeName)](#oh_gamepad_buttonevent_getbuttoncodename) | - | Obtains the button name from a button event. |
| [GameController_ErrorCode OH_GamePad_PressedButtons_GetCount(const struct GamePad_ButtonEvent* buttonEvent, int32_t* count)](#oh_gamepad_pressedbuttons_getcount) | - | Obtains the number of pressed buttons from a button event. |
| [GameController_ErrorCode OH_GamePad_PressedButtons_GetButtonInfo(const struct GamePad_ButtonEvent* buttonEvent, const int32_t index, GamePad_PressedButton** pressedButton)](#oh_gamepad_pressedbuttons_getbuttoninfo) | - | Obtains the button information at a specified index from a button event. |
| [GameController_ErrorCode OH_GamePad_DestroyPressedButton(GamePad_PressedButton** pressedButton)](#oh_gamepad_destroypressedbutton) | - | Destroys a pressed button instance. |
| [GameController_ErrorCode OH_GamePad_PressedButton_GetButtonCode(const struct GamePad_PressedButton* pressedButton, int32_t* code)](#oh_gamepad_pressedbutton_getbuttoncode) | - | Obtains the button code from a pressed button. |
| [GameController_ErrorCode OH_GamePad_PressedButton_GetButtonCodeName(const struct GamePad_PressedButton* pressedButton, char** codeName)](#oh_gamepad_pressedbutton_getbuttoncodename) | - | Obtains the button name from a pressed button. |
| [GameController_ErrorCode OH_GamePad_ButtonEvent_GetActionTime(const struct GamePad_ButtonEvent* buttonEvent, int64_t* actionTime)](#oh_gamepad_buttonevent_getactiontime) | - | Obtains the action time from a button event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetDeviceId(const struct GamePad_AxisEvent* axisEvent, char** deviceId)](#oh_gamepad_axisevent_getdeviceid) | - | Obtains the device ID from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetAxisSourceType(const struct GamePad_AxisEvent* axisEvent, GamePad_AxisSourceType* axisSourceType)](#oh_gamepad_axisevent_getaxissourcetype) | - | Obtains the source type of an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetXAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_getxaxisvalue) | - | Obtains the X-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetYAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_getyaxisvalue) | - | Obtains the Y-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetZAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_getzaxisvalue) | - | Obtains the Z-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetRZAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_getrzaxisvalue) | - | Obtains the RZ-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetHatXAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_gethatxaxisvalue) | - | Obtains the HatX-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetHatYAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_gethatyaxisvalue) | - | Obtains the HatY-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetBrakeAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_getbrakeaxisvalue) | - | Obtains the Brake-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetGasAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)](#oh_gamepad_axisevent_getgasaxisvalue) | - | Obtains the Gas-axis value from an axis event. |
| [GameController_ErrorCode OH_GamePad_AxisEvent_GetActionTime(const struct GamePad_AxisEvent* axisEvent, int64_t* actionTime)](#oh_gamepad_axisevent_getactiontime) | - | Obtains the action time from an axis event. |

#### Enum Description

#### GamePad_AxisSourceType

```
enum GamePad_AxisSourceType
```

**Description**

Defines source types of gamepad axis events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

| Value | Description |
| --- | --- |
| DPAD = 0 | The axis event comes from the directional pad (D-pad). **Since:** 21 |
| LEFT_THUMBSTICK = 1 | The axis event comes from the left thumbstick. **Since:** 21 |
| RIGHT_THUMBSTICK = 2 | The axis event comes from the right thumbstick. **Since:** 21 |
| LEFT_TRIGGER = 3 | The axis event comes from the left trigger. **Since:** 21 |
| RIGHT_TRIGGER = 4 | The axis event comes from the right trigger. **Since:** 21 |

#### GamePad_Button_ActionType

```
enum GamePad_Button_ActionType
```

**Description**

Defines action types of gamepad button events.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

| Value | Description |
| --- | --- |
| DOWN = 0 | The button is pressed. **Since:** 21 |
| UP = 1 | The button is released. **Since:** 21 |

#### Function Description

#### GamePad_ButtonInputMonitorCallback()

```
typedef void(*GamePad_ButtonInputMonitorCallback)(const struct GamePad_ButtonEvent* buttonEvent)
```

**Description**

Defines the callback function used by the button event listener registration API. The callback is triggered when a player presses a button.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| const struct GamePad_ButtonEvent* buttonEvent | Input parameter. Pointer to the gamepad key event [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent). |

#### GamePad_AxisInputMonitorCallback()

```
typedef void(*GamePad_AxisInputMonitorCallback)(const struct GamePad_AxisEvent* axisEvent)
```

**Description**

Defines the callback function used by the axis event listener registration API. The callback is triggered when a player operates a joystick.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| const struct GamePad_AxisEvent* axisEvent | Input parameter. Pointer to the gamepad axis event [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent). |

#### OH_GamePad_ButtonEvent_GetDeviceId()

```
GameController_ErrorCode OH_GamePad_ButtonEvent_GetDeviceId(const struct GamePad_ButtonEvent* buttonEvent, char** deviceId)
```

**Description**

Obtains the device ID from a button event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent)* buttonEvent | Pointer to the [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) instance. The pointer cannot be null. |
| char** deviceId | Output parameter. Double pointer to the device ID. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **buttonEvent** or **deviceId** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the device has insufficient memory, [GAME_CONTROLLER_NO_MEMORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonEvent_GetButtonAction()

```
GameController_ErrorCode OH_GamePad_ButtonEvent_GetButtonAction(const struct GamePad_ButtonEvent* buttonEvent, GamePad_Button_ActionType* actionType)
```

**Description**

Obtains the button action type from a button event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent)* buttonEvent | Pointer to the [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) instance. The pointer cannot be null. |
| [GamePad_Button_ActionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_button_actiontype)* actionType | Output parameter. Button action type. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **buttonEvent** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonEvent_GetButtonCode()

```
GameController_ErrorCode OH_GamePad_ButtonEvent_GetButtonCode(const struct GamePad_ButtonEvent* buttonEvent, int32_t* code)
```

**Description**

Obtains the button code from a button event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent)* buttonEvent | Pointer to the [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) instance. The pointer cannot be null. |
| int32_t* code | Output parameter. Button code. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **buttonEvent** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonEvent_GetButtonCodeName()

```
GameController_ErrorCode OH_GamePad_ButtonEvent_GetButtonCodeName(const struct GamePad_ButtonEvent* buttonEvent, char** codeName)
```

**Description**

Obtains the button name from a button event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent)* buttonEvent | Pointer to the [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) instance. The pointer cannot be null. |
| char** codeName | Output parameter. Double pointer to the button name. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **buttonEvent** or **codeName** is null. [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the device has insufficient memory, [GAME_CONTROLLER_NO_MEMORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_PressedButtons_GetCount()

```
GameController_ErrorCode OH_GamePad_PressedButtons_GetCount(const struct GamePad_ButtonEvent* buttonEvent, int32_t* count)
```

**Description**

Obtains the number of pressed buttons from a button event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent)* buttonEvent | Pointer to the [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) instance. The pointer cannot be null. |
| int32_t* count | Output parameter. Number of buttons. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **buttonEvent** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_PressedButtons_GetButtonInfo()

```
GameController_ErrorCode OH_GamePad_PressedButtons_GetButtonInfo(const struct GamePad_ButtonEvent* buttonEvent, const int32_t index, GamePad_PressedButton** pressedButton)
```

**Description**

Obtains the button information at a specified index from a button event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent)* buttonEvent | Pointer to the [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) instance. The pointer cannot be null. |
| const int32_t index | Button index. |
| [GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton)** pressedButton | Output parameter. Double pointer to the pressed button. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **buttonEvent** is null, or **index** is less than 0 or greater than or equal to the total number of keys, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_DestroyPressedButton()

```
GameController_ErrorCode OH_GamePad_DestroyPressedButton(GamePad_PressedButton** pressedButton)
```

**Description**

Destroys a pressed button instance.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton)** pressedButton | Double pointer to the [GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton) instance. The pointer cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **pressedButton** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_PressedButton_GetButtonCode()

```
GameController_ErrorCode OH_GamePad_PressedButton_GetButtonCode(const struct GamePad_PressedButton* pressedButton, int32_t* code)
```

**Description**

Obtains the button code from a pressed button.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton)* pressedButton | Pointer to the [GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton) instance. The pointer cannot be null. |
| int32_t* code | Output parameter. Button code. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **pressedButton** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_PressedButton_GetButtonCodeName()

```
GameController_ErrorCode OH_GamePad_PressedButton_GetButtonCodeName(const struct GamePad_PressedButton* pressedButton, char** codeName)
```

**Description**

Obtains the button name from a pressed button.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton)* pressedButton | Pointer to the [GamePad_PressedButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-pressedbutton) instance. The pointer cannot be null. |
| char** codeName | Output parameter. Double pointer to the button name. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **pressedButton** or **codeName** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the device has insufficient memory, [GAME_CONTROLLER_NO_MEMORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_ButtonEvent_GetActionTime()

```
GameController_ErrorCode OH_GamePad_ButtonEvent_GetActionTime(const struct GamePad_ButtonEvent* buttonEvent, int64_t* actionTime)
```

**Description**

Obtains the action time from a button event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent)* buttonEvent | Pointer to the [GamePad_ButtonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-buttonevent) instance. The pointer cannot be null. |
| int64_t* actionTime | Output parameter. Action time. Unix timestamp, in milliseconds. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, returns [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode).If the **buttonEvent** parameter is null, returns [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode). |

#### OH_GamePad_AxisEvent_GetDeviceId()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetDeviceId(const struct GamePad_AxisEvent* axisEvent, char** deviceId)
```

**Description**

Obtains the device ID from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| char** deviceId | Output parameter. Double pointer to the device ID. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If **axisEvent** or **deviceId** is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the device has insufficient memory, [GAME_CONTROLLER_NO_MEMORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetAxisSourceType()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetAxisSourceType(const struct GamePad_AxisEvent* axisEvent, GamePad_AxisSourceType* axisSourceType)
```

**Description**

Obtains the source type of an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| [GamePad_AxisSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-pad-event-h#gamepad_axissourcetype)* axisSourceType | Output parameter. Source type of the axis event. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, returns [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode).If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetXAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetXAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the X-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetYAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetYAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the Y-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetZAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetZAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the Z-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, returns [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode).If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetRZAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetRZAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the RZ-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, returns [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode).If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetHatXAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetHatXAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the HatX-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetHatYAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetHatYAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the HatY-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetBrakeAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetBrakeAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the Brake-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetGasAxisValue()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetGasAxisValue(const struct GamePad_AxisEvent* axisEvent, double* axisValue)
```

**Description**

Obtains the Gas-axis value from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| double* axisValue | Output parameter. Pointer to the axis value. Value range: [-1.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, returns [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode).If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |

#### OH_GamePad_AxisEvent_GetActionTime()

```
GameController_ErrorCode OH_GamePad_AxisEvent_GetActionTime(const struct GamePad_AxisEvent* axisEvent, int64_t* actionTime)
```

**Description**

Obtains the action time from an axis event.

**System capability:** SystemCapability.Game.GameController

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [const struct GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent)* axisEvent | Pointer to the [GamePad_AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-gamecontroller-gamepad-axisevent) instance. The pointer cannot be null. |
| int64_t* actionTime | Output parameter. Action time. Unix timestamp, in milliseconds. |

**Return value**

| Type | Description |
| --- | --- |
| [GameController_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) | If the operation is successful, [GAME_CONTROLLER_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned.If the **axisEvent** parameter is null, [GAME_CONTROLLER_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-game-controller-type-h#gamecontroller_errorcode) is returned. |
