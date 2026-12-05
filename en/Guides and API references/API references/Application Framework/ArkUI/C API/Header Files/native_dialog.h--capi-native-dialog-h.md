---
title: "native_dialog.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h
fileName: capi-native-dialog-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:58:04"
---
# native_dialog.h

#### Overview

Declares a set of custom dialog box APIs of ArkUI on the native side. These APIs support creating, displaying, updating, and closing custom dialog boxes, setting dialog box styles, backgrounds, borders, shadows, and other attributes, and registering listeners for dialog box lifecycle events. They are suitable for scenarios where flexible dialog box interactions need to be implemented on the native side.

**File to include**: <arkui/native_dialog.h>

**Library**: libace_ndk.z.so

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Sample**: [NativeDialogSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeDialogSample)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_NativeDialogAPI_1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialogapi-1) | ArkUI_NativeDialogAPI_1 | Provides a collection of native-side custom dialog box APIs provided by ArkUI. |
| [ArkUI_NativeDialogAPI_2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialogapi-2) | ArkUI_NativeDialogAPI_2 | Provides a collection of native-side custom dialog box APIs provided by ArkUI. |
| [ArkUI_NativeDialogAPI_3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialogapi-3) | ArkUI_NativeDialogAPI_3 | Provides a collection of native-side custom dialog box APIs provided by ArkUI. |
| [ArkUI_DialogDismissEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-dialogdismissevent) | ArkUI_DialogDismissEvent | Defines a dialog box dismiss event. |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions) | ArkUI_CustomDialogOptions | Defines custom dialog box options. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_DismissReason](#arkui_dismissreason) | ArkUI_DismissReason | Enumerates the actions for triggering closure of the dialog box. |
| [ArkUI_LevelMode](#arkui_levelmode) | ArkUI_LevelMode | Enumerates the display level modes of the dialog box. |
| [ArkUI_ImmersiveMode](#arkui_immersivemode) | ArkUI_ImmersiveMode | Enumerates the display areas of the embedded dialog box overlay. |
| [OH_ArkUI_DialogDisplayModeInSubWindow](#oh_arkui_dialogdisplaymodeinsubwindow) | OH_ArkUI_DialogDisplayModeInSubWindow | Enumerates the display modes of the dialog box in the subwindow. |
| [ArkUI_DialogState](#arkui_dialogstate) | ArkUI_DialogState | Enumerates dialog box states. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef bool (*ArkUI_OnWillDismissEvent)(int32_t reason)](#arkui_onwilldismissevent) | ArkUI_OnWillDismissEvent | Defines a pointer to the callback invoked when the dialog box is closed. |
| [typedef void (*ArkUI_OpenDialogCallback)(int32_t errorCode, int32_t dialogId, void* userData)](#arkui_opendialogcallback) | ArkUI_OpenDialogCallback | Defines a pointer to the callback invoked when the dialog box is displayed. |
| [void OH_ArkUI_DialogDismissEvent_SetShouldBlockDismiss(ArkUI_DialogDismissEvent* event, bool shouldBlockDismiss)](#oh_arkui_dialogdismissevent_setshouldblockdismiss) | - | Sets whether to block the system behavior of dismissing a dialog box. |
| [void* OH_ArkUI_DialogDismissEvent_GetUserData(ArkUI_DialogDismissEvent* event)](#oh_arkui_dialogdismissevent_getuserdata) | - | Obtains the pointer to user data in a dialog box dismiss event object. |
| [int32_t OH_ArkUI_DialogDismissEvent_GetDismissReason(ArkUI_DialogDismissEvent* event)](#oh_arkui_dialogdismissevent_getdismissreason) | - | Obtains the dismissal reason from a dialog box dismiss event object. |
| [int32_t OH_ArkUI_CustomDialog_OpenDialog(ArkUI_CustomDialogOptions* options, void (*callback)(int32_t dialogId))](#oh_arkui_customdialog_opendialog) | - | Displays a custom dialog box. |
| [void OH_ArkUI_CustomDialog_OpenDialogWithCallback(ArkUI_CustomDialogOptions* options, void* userData, ArkUI_OpenDialogCallback callback)](#oh_arkui_customdialog_opendialogwithcallback) | - | Displays a custom dialog box and returns the result and dialog box ID through the callback. |
| [int32_t OH_ArkUI_CustomDialog_UpdateDialog(ArkUI_CustomDialogOptions* options, void (*callback)(int32_t dialogId))](#oh_arkui_customdialog_updatedialog) | - | Updates a custom dialog box. |
| [int32_t OH_ArkUI_CustomDialog_CloseDialog(int32_t dialogId)](#oh_arkui_customdialog_closedialog) | - | Closes a custom dialog box. |
| [ArkUI_CustomDialogOptions* OH_ArkUI_CustomDialog_CreateOptions(ArkUI_NodeHandle content)](#oh_arkui_customdialog_createoptions) | - | Creates custom dialog box options. |
| [void OH_ArkUI_CustomDialog_DisposeOptions(ArkUI_CustomDialogOptions* options)](#oh_arkui_customdialog_disposeoptions) | - | Disposes of the custom dialog box options. |
| [int32_t OH_ArkUI_CustomDialog_SetLevelMode(ArkUI_CustomDialogOptions* options, ArkUI_LevelMode levelMode)](#oh_arkui_customdialog_setlevelmode) | - | Sets the display level of the dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetLevelUniqueId(ArkUI_CustomDialogOptions* options, int32_t uniqueId)](#oh_arkui_customdialog_setleveluniqueid) | - | Sets the ID of the node under the dialog box's display level. |
| [int32_t OH_ArkUI_CustomDialog_SetImmersiveMode(ArkUI_CustomDialogOptions* options, ArkUI_ImmersiveMode immersiveMode)](#oh_arkui_customdialog_setimmersivemode) | - | Sets the display area of the embedded dialog box overlay. |
| [int32_t OH_ArkUI_CustomDialog_SetBackgroundColor(ArkUI_CustomDialogOptions* options, uint32_t backgroundColor)](#oh_arkui_customdialog_setbackgroundcolor) | - | Sets the background color of a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetCornerRadius(ArkUI_CustomDialogOptions* options, float topLeft, float topRight, float bottomLeft, float bottomRight)](#oh_arkui_customdialog_setcornerradius) | - | Sets the corner radius for a custom dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetBorderWidth(ArkUI_CustomDialogOptions* options, float top, float right, float bottom, float left, ArkUI_LengthMetricUnit unit)](#oh_arkui_customdialog_setborderwidth) | - | Sets the border width of a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetBorderColor(ArkUI_CustomDialogOptions* options, uint32_t top, uint32_t right, uint32_t bottom, uint32_t left)](#oh_arkui_customdialog_setbordercolor) | - | Sets the border color of the dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetBorderStyle(ArkUI_CustomDialogOptions* options, int32_t top, int32_t right, int32_t bottom, int32_t left)](#oh_arkui_customdialog_setborderstyle) | - | Sets the border style of a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetWidth(ArkUI_CustomDialogOptions* options, float width, ArkUI_LengthMetricUnit unit)](#oh_arkui_customdialog_setwidth) | - | Sets the width of the dialog box background. |
| [int32_t OH_ArkUI_CustomDialog_SetHeight(ArkUI_CustomDialogOptions* options, float height, ArkUI_LengthMetricUnit unit)](#oh_arkui_customdialog_setheight) | - | Sets the height of the dialog box background. |
| [int32_t OH_ArkUI_CustomDialog_SetShadow(ArkUI_CustomDialogOptions* options, ArkUI_ShadowStyle shadow)](#oh_arkui_customdialog_setshadow) | - | Sets the shadow of the dialog box background. |
| [int32_t OH_ArkUI_CustomDialog_SetCustomShadow(ArkUI_CustomDialogOptions* options, const ArkUI_AttributeItem* customShadow)](#oh_arkui_customdialog_setcustomshadow) | - | Sets the shadow of the dialog box background. |
| [int32_t OH_ArkUI_CustomDialog_SetBackgroundBlurStyle(ArkUI_CustomDialogOptions* options, ArkUI_BlurStyle blurStyle)](#oh_arkui_customdialog_setbackgroundblurstyle) | - | Sets the background blur style of the dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetAlignment(ArkUI_CustomDialogOptions* options, int32_t alignment, float offsetX, float offsetY)](#oh_arkui_customdialog_setalignment) | - | Sets the alignment mode of a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetModalMode(ArkUI_CustomDialogOptions* options, bool isModal)](#oh_arkui_customdialog_setmodalmode) | - | Sets the modal mode for a custom dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetAutoCancel(ArkUI_CustomDialogOptions* options, bool autoCancel)](#oh_arkui_customdialog_setautocancel) | - | Specifies whether to allow users to touch the mask to dismiss the custom dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetSubwindowMode(ArkUI_CustomDialogOptions* options, bool showInSubwindow)](#oh_arkui_customdialog_setsubwindowmode) | - | Sets whether to display the dialog box in a subwindow. |
| [int32_t OH_ArkUI_CustomDialog_SetDisplayModeInSubWindow(ArkUI_CustomDialogOptions* options, OH_ArkUI_DialogDisplayModeInSubWindow displayModeInSubWindow)](#oh_arkui_customdialog_setdisplaymodeinsubwindow) | - | Sets the display mode of the dialog box in the subwindow. |
| [int32_t OH_ArkUI_NativeModule_CustomDialog_SetSystemMaterial(ArkUI_NativeDialogHandle handle, ArkUI_ImmersiveMaterialHandle material)](#oh_arkui_nativemodule_customdialog_setsystemmaterial) | - | Sets the immersive material for a specified dialog box. |
| [int32_t OH_ArkUI_NativeModule_CustomDialog_SetSystemMaterialInOptions(ArkUI_CustomDialogOptions* options, ArkUI_ImmersiveMaterialHandle material)](#oh_arkui_nativemodule_customdialog_setsystemmaterialinoptions) | - | Sets the immersive material attributes for a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetMask(ArkUI_CustomDialogOptions* options, uint32_t maskColor, const ArkUI_Rect* maskRect)](#oh_arkui_customdialog_setmask) | - | Sets the mask for a custom dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetKeyboardAvoidMode(ArkUI_CustomDialogOptions* options, ArkUI_KeyboardAvoidMode keyboardAvoidMode)](#oh_arkui_customdialog_setkeyboardavoidmode) | - | Sets the keyboard avoidance mode of a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetHoverModeEnabled(ArkUI_CustomDialogOptions* options, bool enabled)](#oh_arkui_customdialog_sethovermodeenabled) | - | Sets whether to enable the hover mode for a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetHoverModeArea(ArkUI_CustomDialogOptions* options, ArkUI_HoverModeAreaType hoverModeAreaType)](#oh_arkui_customdialog_sethovermodearea) | - | Sets the default display area of a dialog box in hover mode. |
| [int32_t OH_ArkUI_CustomDialog_RegisterOnWillDismissCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(ArkUI_DialogDismissEvent* event))](#oh_arkui_customdialog_registeronwilldismisscallback) | - | Registers a callback for the dismissal event of a custom dialog box. |
| [int32_t OH_ArkUI_CustomDialog_RegisterOnWillAppearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))](#oh_arkui_customdialog_registeronwillappearcallback) | - | Registers a callback to be invoked when the specified custom dialog box is about to appear. |
| [int32_t OH_ArkUI_CustomDialog_RegisterOnDidAppearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))](#oh_arkui_customdialog_registerondidappearcallback) | - | Registers a callback to be invoked when the specified custom dialog box appears. |
| [int32_t OH_ArkUI_CustomDialog_RegisterOnWillDisappearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))](#oh_arkui_customdialog_registeronwilldisappearcallback) | - | Registers a callback to be invoked when the specified custom dialog box is about to disappear. |
| [int32_t OH_ArkUI_CustomDialog_RegisterOnDidDisappearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))](#oh_arkui_customdialog_registerondiddisappearcallback) | - | Registers a callback to be invoked when the specified custom dialog box disappears. |
| [int32_t OH_ArkUI_CustomDialog_GetState(ArkUI_NativeDialogHandle handle, ArkUI_DialogState* state)](#oh_arkui_customdialog_getstate) | - | Obtains the state of a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetBackgroundBlurStyleOptions(ArkUI_CustomDialogOptions* options, const ArkUI_AttributeItem* backgroundBlurStyleOptions)](#oh_arkui_customdialog_setbackgroundblurstyleoptions) | - | Sets the background blur effect for a dialog box. |
| [int32_t OH_ArkUI_CustomDialog_SetBackgroundEffect(ArkUI_CustomDialogOptions* options, const ArkUI_AttributeItem* backgroundEffect)](#oh_arkui_customdialog_setbackgroundeffect) | - | Sets the background effect parameters for a dialog box. |

#### Enum Description

#### ArkUI_DismissReason

```
enum ArkUI_DismissReason
```

**Description**

Enumerates the actions for triggering closure of the dialog box.

**Since**: 12

| Value | Description |
| --- | --- |
| DIALOG_DISMISS_BACK_PRESS = 0 | Touching the Back button, swiping left or right on the screen, or pressing the Esc key. |
| DIALOG_DISMISS_TOUCH_OUTSIDE = 1 | Touching the mask. |
| DIALOG_DISMISS_CLOSE_BUTTON = 2 | Touching the Close button. |
| DIALOG_DISMISS_SLIDE_DOWN = 3 | Sliding down. |

#### ArkUI_LevelMode

```
enum ArkUI_LevelMode
```

**Description**

Enumerates the display level modes of the dialog box.

**Since**: 15

| Value | Description |
| --- | --- |
| ARKUI_LEVEL_MODE_OVERLAY = 0 | The dialog box is displayed above all other application content. |
| ARKUI_LEVEL_MODE_EMBEDDED = 1 | The dialog box is embedded within the application's page content. |

#### ArkUI_ImmersiveMode

```
enum ArkUI_ImmersiveMode
```

**Description**

Enumerates the display areas of the embedded dialog box overlay.

**Since**: 15

| Value | Description |
| --- | --- |
| ARKUI_IMMERSIVE_MODE_DEFAULT = 0 | The dialog box overlay follows the layout constraints of its parent node. |
| ARKUI_IMMERSIVE_MODE_EXTEND = 1 | The dialog box overlay can extend to cover the status bar and navigation bar for a more immersive look. |

#### OH_ArkUI_DialogDisplayModeInSubWindow

```
enum OH_ArkUI_DialogDisplayModeInSubWindow
```

**Description**

Enumerates the display modes of the dialog box in the subwindow.

**Since**: 26.0.0

| Value | Description |
| --- | --- |
| OH_ARKUI_DIALOG_DISPLAY_MODE_SCREEN_BASED = 0 | The dialog box is displayed in the center of the screen. |
| OH_ARKUI_DIALOG_DISPLAY_MODE_WINDOW_BASED = 1 | The dialog box is displayed in the center of the application window. |

#### ArkUI_DialogState

```
enum ArkUI_DialogState
```

**Description**

Enumerates dialog box states.

**Since**: 20

| Value | Description |
| --- | --- |
| DIALOG_UNINITIALIZED = 0 | State before the controller is bound to the dialog box. |
| DIALOG_INITIALIZED = 1 | State after the controller is bound to the dialog box. |
| DIALOG_APPEARING = 2 | State during the dialog box appearance animation. |
| DIALOG_APPEARED = 3 | State after the dialog display appearance ends. |
| DIALOG_DISAPPEARING = 4 | State during the dialog box disappearance animation. |
| DIALOG_DISAPPEARED = 5 | State after the dialog box disappearance animation ends. |

#### Function Description

#### ArkUI_OnWillDismissEvent()

```
typedef bool (*ArkUI_OnWillDismissEvent)(int32_t reason)
```

**Description**

Defines a pointer to the callback invoked when the dialog box is closed.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| int32_t reason | Reason for dialog box dismissal, which is specified by [ArkUI_DismissReason](#arkui_dismissreason). |

**Returns**

| Type | Description |
| --- | --- |
| bool | Any return value indicates that the dialog box will not be closed. |

#### OH_ArkUI_DialogDismissEvent_SetShouldBlockDismiss()

```
void OH_ArkUI_DialogDismissEvent_SetShouldBlockDismiss(ArkUI_DialogDismissEvent* event, bool shouldBlockDismiss)
```

**Description**

Sets whether to block the system behavior of dismissing a dialog box. The value **true** indicates that the system behavior is blocked and the dialog box is not dismissed, and **false** indicates that it is not blocked. When there are important unfinished operations in the dialog box (such as unsaved form data or payment confirmation), you can set **shouldBlockDismiss** to **true** to prevent users from dismissing the dialog box through system methods such as touching the Back button, swiping left or right on the screen, or pressing the Esc key, forcing them to complete the operation or tap the dismissal button.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_DialogDismissEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-dialogdismissevent)* event | Pointer to a dialog box dismiss event object. |
| bool shouldBlockDismiss | Whether to block the system behavior of dismissing the dialog box. The value **true** indicates that the system behavior is blocked and the dialog box is not dismissed; **false** indicates that the system behavior is not blocked and the dialog box is allowed to be dismissed. |

#### OH_ArkUI_DialogDismissEvent_GetUserData()

```
void* OH_ArkUI_DialogDismissEvent_GetUserData(ArkUI_DialogDismissEvent* event)
```

**Description**

Obtains the pointer to user data in a dialog box dismiss event object.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_DialogDismissEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-dialogdismissevent)* event | Pointer to a dialog box dismiss event object. |

**Returns**

| Type | Description |
| --- | --- |
| void* | Pointer to the user-defined data passed in when registering the callback. It is commonly used to obtain context information in the callback function. |

#### OH_ArkUI_DialogDismissEvent_GetDismissReason()

```
int32_t OH_ArkUI_DialogDismissEvent_GetDismissReason(ArkUI_DialogDismissEvent* event)
```

**Description**

Obtains the dismissal reason from a dialog box dismiss event object.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_DialogDismissEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-dialogdismissevent)* event | Pointer to a dialog box dismiss event object. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Dismissal reason, or **-1** if an exception occurs. [DIALOG_DISMISS_BACK_PRESS](#arkui_dismissreason): touching the Back button, swiping left or right on the screen, or pressing the Esc key. [DIALOG_DISMISS_TOUCH_OUTSIDE](#arkui_dismissreason): touching the mask. [DIALOG_DISMISS_CLOSE_BUTTON](#arkui_dismissreason): touching the close button. [DIALOG_DISMISS_SLIDE_DOWN](#arkui_dismissreason): swiping down. |

#### OH_ArkUI_CustomDialog_OpenDialog()

```
int32_t OH_ArkUI_CustomDialog_OpenDialog(ArkUI_CustomDialogOptions* options, void (*callback)(int32_t dialogId))
```

**Description**

Displays a custom dialog box.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void (*callback)(int32_t dialogId) | Pointer to the callback invoked when the dialog box is displayed, which returns the dialog box ID. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### ArkUI_OpenDialogCallback()

```
typedef void (*ArkUI_OpenDialogCallback)(int32_t errorCode, int32_t dialogId, void* userData)
```

**Description**

Defines a pointer to the callback invoked when the dialog box is displayed.

**Since**: 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| int32_t errorCode | Result of displaying the dialog box. [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode): The operation is successful. [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode): A parameter error occurs. [ARKUI_ERROR_CODE_DIALOG_NODE_MOUNT_FAILURE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode): The dialog box cannot be displayed because the node fails to be mounted. [ARKUI_ERROR_CODE_DIALOG_SUBWINDOW_CREATE_FAILURE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode): The dialog box cannot be displayed because the subwindow fails to be created. |
| int32_t dialogId | ID of the dialog box. The value **-1** is returned when the dialog box cannot be displayed. |
| void* userData | Pointer to the user-defined data. |

#### OH_ArkUI_CustomDialog_OpenDialogWithCallback()

```
void OH_ArkUI_CustomDialog_OpenDialogWithCallback(ArkUI_CustomDialogOptions* options, void* userData, ArkUI_OpenDialogCallback callback)
```

**Description**

Displays a custom dialog box.

**Since**: 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void* userData | Pointer to the user-defined data. |
| [ArkUI_OpenDialogCallback](#arkui_opendialogcallback) callback | Callback invoked when the dialog box is displayed. The input parameters are the error code and the dialog box ID. |

#### OH_ArkUI_CustomDialog_UpdateDialog()

```
int32_t OH_ArkUI_CustomDialog_UpdateDialog(ArkUI_CustomDialogOptions* options, void (*callback)(int32_t dialogId))
```

**Description**

Updates a custom dialog box.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void (*callback)(int32_t dialogId) | Pointer to the callback for updating the dialog box, which returns the dialog box ID. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_CloseDialog()

```
int32_t OH_ArkUI_CustomDialog_CloseDialog(int32_t dialogId)
```

**Description**

Closes a custom dialog box.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| int32_t dialogId | ID of the dialog box to close. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_CreateOptions()

```
ArkUI_CustomDialogOptions* OH_ArkUI_CustomDialog_CreateOptions(ArkUI_NodeHandle content)
```

**Description**

Creates custom dialog box options.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) content | Pointer to the content node of the custom dialog box. The type is **ArkUI_NodeHandle**. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* | Pointer to the custom dialog box configuration. |

#### OH_ArkUI_CustomDialog_DisposeOptions()

```
void OH_ArkUI_CustomDialog_DisposeOptions(ArkUI_CustomDialogOptions* options)
```

**Description**

Disposes of the custom dialog box options.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the custom dialog box configuration. |

#### OH_ArkUI_CustomDialog_SetLevelMode()

```
int32_t OH_ArkUI_CustomDialog_SetLevelMode(ArkUI_CustomDialogOptions* options, ArkUI_LevelMode levelMode)
```

**Description**

Sets the display level of the dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the custom dialog box configuration. |
| [ArkUI_LevelMode](#arkui_levelmode) levelMode | Display level of the dialog box. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetLevelUniqueId()

```
int32_t OH_ArkUI_CustomDialog_SetLevelUniqueId(ArkUI_CustomDialogOptions* options, int32_t uniqueId)
```

**Description**

Sets the ID of the node under the dialog box's display level.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the custom dialog box configuration. |
| int32_t uniqueId | ID of the node under the dialog box's display level. The dialog box will be displayed on the same page as this node. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetImmersiveMode()

```
int32_t OH_ArkUI_CustomDialog_SetImmersiveMode(ArkUI_CustomDialogOptions* options, ArkUI_ImmersiveMode immersiveMode)
```

**Description**

Sets the display area of the embedded dialog box overlay.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the custom dialog box configuration. |
| [ArkUI_ImmersiveMode](#arkui_immersivemode) immersiveMode | Area covered by the mask of an embedded dialog box. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetBackgroundColor()

```
int32_t OH_ArkUI_CustomDialog_SetBackgroundColor(ArkUI_CustomDialogOptions* options, uint32_t backgroundColor)
```

**Description**

Sets the background color of a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| uint32_t backgroundColor | Background color of the dialog box, in 0xARGB format. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetCornerRadius()

```
int32_t OH_ArkUI_CustomDialog_SetCornerRadius(ArkUI_CustomDialogOptions* options, float topLeft, float topRight, float bottomLeft, float bottomRight)
```

**Description**

Sets the corner radius for a custom dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| float topLeft | Radius of the upper left corner of the dialog box, in vp. Default value: 32 vp. |
| float topRight | Radius of the upper right corner of the dialog box, in vp. Default value: 32 vp. |
| float bottomLeft | Radius of the lower left corner of the dialog box, in vp. Default value: 32 vp. |
| float bottomRight | Radius of the lower right corner of the dialog box, in vp. Default value: 32 vp. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetBorderWidth()

```
int32_t OH_ArkUI_CustomDialog_SetBorderWidth(ArkUI_CustomDialogOptions* options, float top, float right, float bottom, float left, ArkUI_LengthMetricUnit unit)
```

**Description**

Sets the border width of a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| float top | Width of the top border of the dialog box, in vp. |
| float right | Width of the right border of the dialog box, in vp. |
| float bottom | Width of the bottom border of the dialog box, in vp. |
| float left | Width of the left border of the dialog box, in vp. |
| [ArkUI_LengthMetricUnit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_lengthmetricunit) unit | Unit of the width. The default value is **vp**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetBorderColor()

```
int32_t OH_ArkUI_CustomDialog_SetBorderColor(ArkUI_CustomDialogOptions* options, uint32_t top, uint32_t right, uint32_t bottom, uint32_t left)
```

**Description**

Sets the border color of the dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| uint32_t top | Color of the top border of the dialog box, in 0xARGB format. |
| uint32_t right | Color of the right border of the dialog box, in 0xARGB format. |
| uint32_t bottom | Color of the bottom border of the dialog box, in 0xARGB format. |
| uint32_t left | Color of the left border of the dialog box, in 0xARGB format. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetBorderStyle()

```
int32_t OH_ArkUI_CustomDialog_SetBorderStyle(ArkUI_CustomDialogOptions* options, int32_t top, int32_t right, int32_t bottom, int32_t left)
```

**Description**

Sets the border style of a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| int32_t top | Style of the top border of the dialog box. The default value is **ARKUI_BORDER_STYLE_SOLID**. |
| int32_t right | Style of the right border of the dialog box. The default value is **ARKUI_BORDER_STYLE_SOLID**. |
| int32_t bottom | Style of the bottom border of the dialog box. The default value is **ARKUI_BORDER_STYLE_SOLID**. |
| int32_t left | Style of the left border of the dialog box. The default value is **ARKUI_BORDER_STYLE_SOLID**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetWidth()

```
int32_t OH_ArkUI_CustomDialog_SetWidth(ArkUI_CustomDialogOptions* options, float width, ArkUI_LengthMetricUnit unit)
```

**Description**

Sets the width of the dialog box background.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| float width | Width of the dialog box background, in vp. |
| [ArkUI_LengthMetricUnit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_lengthmetricunit) unit | Unit of the width. The default value is **vp**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetHeight()

```
int32_t OH_ArkUI_CustomDialog_SetHeight(ArkUI_CustomDialogOptions* options, float height, ArkUI_LengthMetricUnit unit)
```

**Description**

Sets the height of the dialog box background.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| float height | Height of the dialog box background, in vp. |
| [ArkUI_LengthMetricUnit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_lengthmetricunit) unit | Unit of the height. The default value is **vp**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetShadow()

```
int32_t OH_ArkUI_CustomDialog_SetShadow(ArkUI_CustomDialogOptions* options, ArkUI_ShadowStyle shadow)
```

**Description**

Sets the shadow of the dialog box background.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [ArkUI_ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#arkui_shadowstyle) shadow | Shadow style of the background, specified by an enumerated value. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetCustomShadow()

```
int32_t OH_ArkUI_CustomDialog_SetCustomShadow(ArkUI_CustomDialogOptions* options, const ArkUI_AttributeItem* customShadow)
```

**Description**

Sets the shadow of the dialog box background.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [const ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem)* customShadow | Custom shadow parameters. The format is consistent with the **NODE_CUSTOM_SHADOW** property in [ArkUI_NodeAttributeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodeattributetype). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetBackgroundBlurStyle()

```
int32_t OH_ArkUI_CustomDialog_SetBackgroundBlurStyle(ArkUI_CustomDialogOptions* options, ArkUI_BlurStyle blurStyle)
```

**Description**

Sets the background blur style of the dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [ArkUI_BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#arkui_blurstyle) blurStyle | Background blur style, specified by an enumerated value. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetAlignment()

```
int32_t OH_ArkUI_CustomDialog_SetAlignment(ArkUI_CustomDialogOptions* options, int32_t alignment, float offsetX, float offsetY)
```

**Description**

Sets the alignment mode of a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| int32_t alignment | Alignment mode of the dialog box. The parameter type is [ArkUI_Alignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-layout-h#arkui_alignment). |
| float offsetX | Horizontal offset of the dialog box. The value is a floating point number, in vp. |
| float offsetY | Vertical offset of the dialog box. The value is a floating point number, in vp. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetModalMode()

```
int32_t OH_ArkUI_CustomDialog_SetModalMode(ArkUI_CustomDialogOptions* options, bool isModal)
```

**Description**

Sets whether to enable the modal mode for a custom dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| bool isModal | Whether to enable the modal window mode. The modal window mode has a mask, and the non-modal window mode has no mask. The value **true** indicates to enable the modal window mode, and **false** indicates the opposite. Default value: **false** |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetAutoCancel()

```
int32_t OH_ArkUI_CustomDialog_SetAutoCancel(ArkUI_CustomDialogOptions* options, bool autoCancel)
```

**Description**

Sets whether to allow users to touch the mask to dismiss the custom dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| bool autoCancel | Whether to allow users to touch the mask to dismiss the dialog box. The value **true** means to allow users to do so, and **false** means the opposite. Default value: **true**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetSubwindowMode()

```
int32_t OH_ArkUI_CustomDialog_SetSubwindowMode(ArkUI_CustomDialogOptions* options, bool showInSubwindow)
```

**Description**

Sets whether to display the dialog box in a subwindow.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

When used together with [OH_ArkUI_CustomDialog_SetDisplayModeInSubWindow](#oh_arkui_customdialog_setdisplaymodeinsubwindow), this API can further set the display mode of the dialog box in the subwindow.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| bool showInSubwindow | Whether to display the dialog box in a subwindow. The value **true** means the dialog box can be displayed outside the main window and in an independent subwindow. The value **false** means the dialog box is displayed within the application, not in an independent subwindow. Default value: **false**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_NativeModule_CustomDialog_SetSystemMaterial()

```
int32_t OH_ArkUI_NativeModule_CustomDialog_SetSystemMaterial(ArkUI_NativeDialogHandle handle, ArkUI_ImmersiveMaterialHandle material)
```

**Description**

Sets the immersive material for a specified dialog box. Immersive materials are classified into different levels based on device computing power. A material level is defined by [ArkUI_MaterialLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#arkui_materiallevel) and can be obtained through [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h#oh_arkui_nativemodule_getglobalmateriallevel). For devices with high- and medium-level computing power, the filter, shadow, ([OH_ArkUI_CustomDialog_SetShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setshadow) or [OH_ArkUI_CustomDialog_SetCustomShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setcustomshadow)), background blur ([OH_ArkUI_CustomDialog_SetBackgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setbackgroundblurstyle)), and background effect ([OH_ArkUI_CustomDialog_SetBackgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setbackgroundeffect)) of the material layer are affected. For devices with low-level computing power, the background color ([OH_ArkUI_CustomDialog_SetBackgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setbackgroundcolor)), background blur ([OH_ArkUI_CustomDialog_SetBackgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setbackgroundblurstyle)), background effect ([OH_ArkUI_CustomDialog_SetBackgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setbackgroundeffect)), border color ([OH_ArkUI_CustomDialog_SetBorderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setbordercolor)), border width ([OH_ArkUI_CustomDialog_SetBorderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setborderwidth)), and shadow ([OH_ArkUI_CustomDialog_SetShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setshadow) or [OH_ArkUI_CustomDialog_SetCustomShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h#oh_arkui_customdialog_setcustomshadow)) are affected. The interactive deformation and flowing light effects automatically take effect based on devices' computing power levels. The interactive deformation and flowing light effects take effect on devices with high-level computing power, the interactive deformation effect takes effect on devices with medium-level computing power, and neither of the two effects takes effect on devices with low-level computing power.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle | Pointer to the custom dialog box controller. |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_NativeModule_CustomDialog_SetSystemMaterialInOptions()

```
int32_t OH_ArkUI_NativeModule_CustomDialog_SetSystemMaterialInOptions(ArkUI_CustomDialogOptions* options, ArkUI_ImmersiveMaterialHandle material)
```

**Description**

Sets the immersive material attributes for a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box parameter object. |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetDisplayModeInSubWindow()

```
int32_t OH_ArkUI_CustomDialog_SetDisplayModeInSubWindow(ArkUI_CustomDialogOptions* options, OH_ArkUI_DialogDisplayModeInSubWindow displayModeInSubWindow)
```

**Description**

Sets the display mode of the dialog box in the subwindow.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

This API takes effect only when the dialog box is set to be displayed in a subwindow by calling [OH_ArkUI_CustomDialog_SetSubwindowMode](#oh_arkui_customdialog_setsubwindowmode).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [OH_ArkUI_DialogDisplayModeInSubWindow](#oh_arkui_dialogdisplaymodeinsubwindow) displayModeInSubWindow | Display mode of the dialog box in the subwindow. The type is [OH_ArkUI_DialogDisplayModeInSubWindow](#oh_arkui_dialogdisplaymodeinsubwindow). Default value: **OH_ARKUI_DIALOG_DISPLAY_MODE_SCREEN_BASED** |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetMask()

```
int32_t OH_ArkUI_CustomDialog_SetMask(ArkUI_CustomDialogOptions* options, uint32_t maskColor, const ArkUI_Rect* maskRect)
```

**Description**

Sets the mask for a custom dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| uint32_t maskColor | Mask color of the dialog box, in 0xARGB format. |
| [const ArkUI_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-rect)* maskRect | Pointer to the mask area. Events within the mask area are not passed through, while events outside the mask area are passed through. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetKeyboardAvoidMode()

```
int32_t OH_ArkUI_CustomDialog_SetKeyboardAvoidMode(ArkUI_CustomDialogOptions* options, ArkUI_KeyboardAvoidMode keyboardAvoidMode)
```

**Description**

Sets the keyboard avoidance mode of a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [ArkUI_KeyboardAvoidMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_keyboardavoidmode) keyboardAvoidMode | Keyboard avoidance mode, specified by an enumerated value. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetHoverModeEnabled()

```
int32_t OH_ArkUI_CustomDialog_SetHoverModeEnabled(ArkUI_CustomDialogOptions* options, bool enabled)
```

**Description**

Sets whether to enable the hover mode for a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| bool enabled | Whether to enable the hover mode for the dialog box. The value **true** indicates to enable the hover mode, and **false** indicates the opposite. Default value: **false**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetHoverModeArea()

```
int32_t OH_ArkUI_CustomDialog_SetHoverModeArea(ArkUI_CustomDialogOptions* options, ArkUI_HoverModeAreaType hoverModeAreaType)
```

**Description**

Sets the default display area of a dialog box in hover mode.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [ArkUI_HoverModeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_hovermodeareatype) hoverModeAreaType | Display area in hover mode, specified by an enumerated value. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_RegisterOnWillDismissCallback()

```
int32_t OH_ArkUI_CustomDialog_RegisterOnWillDismissCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(ArkUI_DialogDismissEvent* event))
```

**Description**

Registers a callback for the dismissal event of a custom dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void* userData | Pointer to the user-defined data. |
| void (*callback)(ArkUI_DialogDismissEvent* event) | Callback for the dismissal event of the custom dialog box. - **event**: input parameter of the callback, which captures the reason for dismissal. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_RegisterOnWillAppearCallback()

```
int32_t OH_ArkUI_CustomDialog_RegisterOnWillAppearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))
```

**Description**

Registers a callback to be invoked when the specified custom dialog box is about to appear.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void* userData | Pointer to the user-defined data. |
| void (*callback)(void* userData) | Pointer to the callback invoked when the dialog box is about to appear. The input parameter **userData** indicates the user-defined data. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_RegisterOnDidAppearCallback()

```
int32_t OH_ArkUI_CustomDialog_RegisterOnDidAppearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))
```

**Description**

Registers a callback to be invoked when the specified custom dialog box appears.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void* userData | Pointer to the user-defined data. |
| void (*callback)(void* userData) | Pointer to the callback invoked when the dialog box appears. The input parameter **userData** indicates the user-defined data. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_RegisterOnWillDisappearCallback()

```
int32_t OH_ArkUI_CustomDialog_RegisterOnWillDisappearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))
```

**Description**

Registers a callback to be invoked when the specified custom dialog box is about to disappear.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void* userData | Pointer to the user-defined data. |
| void (*callback)(void* userData) | Pointer to the callback invoked when the dialog box is about to disappear. The input parameter **userData** indicates the user-defined data. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_RegisterOnDidDisappearCallback()

```
int32_t OH_ArkUI_CustomDialog_RegisterOnDidDisappearCallback(ArkUI_CustomDialogOptions* options, void* userData, void (*callback)(void* userData))
```

**Description**

Registers a callback to be invoked when the specified custom dialog box disappears.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| void* userData | Pointer to the user-defined data. |
| void (*callback)(void* userData) | Pointer to the callback invoked when the dialog box disappears. The input parameter **userData** indicates the user-defined data. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_GetState()

```
int32_t OH_ArkUI_CustomDialog_GetState(ArkUI_NativeDialogHandle handle, ArkUI_DialogState* state)
```

**Description**

Obtains the state of a dialog box.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle | Pointer to the custom dialog box controller. |
| [ArkUI_DialogState](#arkui_dialogstate)* state | Pointer to the state of the custom dialog, used to receive the returned state value. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetBackgroundBlurStyleOptions()

```
int32_t OH_ArkUI_CustomDialog_SetBackgroundBlurStyleOptions(ArkUI_CustomDialogOptions* options, const ArkUI_AttributeItem* backgroundBlurStyleOptions)
```

**Description**

Sets the background blur effect for a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [const ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem)* backgroundBlurStyleOptions | Pointer to the background blur effect for the dialog box. The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter is as follows: .value[0].i32: color mode, specified by an enumerated value of [ArkUI_ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_colormode). .value[1]?.i32: adaptive color mode, specified by an enumerated value of [ArkUI_AdaptiveColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_adaptivecolor). .value[2]?.f32: blur degree. The value range is [0.0, 1.0]. If the value is less than 0.0, the value **0.0** is used. If the value is greater than 1.0, the value **1.0** is used. .value[3]?.u32: brightness of black in the grayscale blur. The value range is [0, 127]. If the value is out of the valid range, **0** is used. .value[4]?.u32: darkening degree of white in the grayscale blur. The value range is [0, 127]. If the value is out of the valid range, **0** is used. .value[5]?.i32: blur activation policy, specified by an enumerated value of [ArkUI_BlurStyleActivePolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#arkui_blurstyleactivepolicy). .value[6]?.u32: background color, in 0xARGB format, of the components within the window after the window loses focus (in which case, the blur effect on the components within the window is removed). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomDialog_SetBackgroundEffect()

```
int32_t OH_ArkUI_CustomDialog_SetBackgroundEffect(ArkUI_CustomDialogOptions* options, const ArkUI_AttributeItem* backgroundEffect)
```

**Description**

Sets the background effect parameters for a dialog box.

This API must be called before the [OH_ArkUI_CustomDialog_OpenDialog](#oh_arkui_customdialog_opendialog) API is invoked.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_CustomDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-customdialogoptions)* options | Pointer to the dialog box configuration. |
| [const ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem)* backgroundEffect | Pointer to the background effect of the dialog box. The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) is as follows: .value[0].f32: blur radius, in vp. .value[1]?.f32: saturation. .value[2]?.f32: brightness. .value[3]?.u32: color, in 0xARGB format. .value[4]?.i32: adaptive color mode, specified by an enumerated value of [ArkUI_AdaptiveColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_adaptivecolor). .value[5]?.u32: brightness of black in the grayscale blur. The value range is [0, 127]. If the value is out of the valid range, **0** is used. .value[6]?.u32: darkening degree of white in the grayscale blur. The value range is [0, 127]. If the value is out of the valid range, **0** is used. .value[7]?.i32: blur activation policy, specified by an enumerated value of [ArkUI_BlurStyleActivePolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#arkui_blurstyleactivepolicy). .value[8]?.u32: background color, in 0xARGB format, of the components within the window after the window loses focus (in which case, the blur effect on the components within the window is removed). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |
