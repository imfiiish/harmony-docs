---
title: "@hms.ai.visibleVoiceControl (Visible Voice Control)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/intents-visible-voice-control-arkts-api
fileName: intents-visible-voice-control-arkts-api
lang: en
section: "Guides and API references > API references > AI > Intents Kit > ArkTS APIs"
updated: "2026-12-02 11:53:36"
---
# @hms.ai.visibleVoiceControl (Visible Voice Control)

#### Module Overview

The @hms.ai.visibleVoiceControl module provides the visible voice control capability, allowing apps to register hot words and process voice execution requests from the voice assistant. The app implements the [VisibleVoiceControlListener](#visiblevoicecontrollistener) listener to receive callbacks for badge allocation, visible voice information query, and action execution (by name, badge index, selection, or control).

For example, a video app registers hot words such as "HD cinema" and "popular movies" on the playback screen using this module. After a user says "Play HD cinema" to Celia, the voice assistant executes the playback operation through the [onExecuteName](#onexecutename) callback notification. Before executing the operation, the app can call [showExecuteUi](#showexecuteui) to display the execution animation, and return the broadcast message through [ExecuteResponse](#executeresponse).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

#### Modules to Import

```
import { visibleVoiceControl } from '@kit.IntentsKit';
```

#### SceneType

Scenario types of visible voice hot words and execution requests.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| VIDEO | 'video' | Video scenario, which is used for video playback control, such as playing, opening, and watching a video. |
| AUDIO | 'audio' | Audio scenario, which is used for audio playback control, such as playing and listening to audio. |
| PAGE | 'page' | Page scenario, which is used for page navigation, such as opening, switching, and jumping to a page. |
| NAVIGATION | 'navigation' | Navigation scenario, which is used for destination navigation, such as navigating to a specific location. |
| SWITCH | 'switch' | Switch scenario, which is used for switch control, such as turning on or off a switch. |
| SETTING_MODE | 'settingMode' | Setting mode scenario, which is used for the setting list page. You can switch or select a list item by voice. |
| EXECUTOR | 'executor' | Executor scenario, which is used for custom execution logic that is not applicable to other scenario types. |
| COMMON | 'common' | General scenario, which is used for general UI elements that are not applicable to specific scenarios. |
| PROGRESS | 'progress' | Progress bar scenario, which is used for adjustable progress controls, such as sliders. |
| SELECTOR | 'selector' | Selector scenario, which is used for multi-option selectors, such as tab pages or drop-down lists. |
| SET_TEMPERATURE | 'setTemperature' | Temperature adjustment scenario, which is used for adjusting the temperature of a temperature control device. |
| SET_LUMINANCE | 'setLuminance' | Brightness adjustment scenario, which is used for brightness adjustment controls. |
| SET_COLOR_TEMPERATURE | 'setColorTemperature' | Color temperature adjustment scenario, which is used for color temperature adjustment controls. |
| SET_CURTAIN | 'setCurtain' | Curtain control scenario, which is used for adjusting the opening and closing degree of curtains. |

#### ActionType

Visible and voiceable action type of the request.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| OPEN | 'open' | Open action, which is used to open or start a target item. |
| CLOSE | 'close' | Close action, which is used to close or remove a target item. |
| RUN | 'run' | Run action, which is used to execute or start a target item. |
| DELETE | 'delete' | Delete action, which is used to remove a target item. |
| ADD | 'add' | Add action, which is used to create or add a new target item. |
| SET | 'set' | Set action, which is used to configure or apply a value to a target item. |
| UP | 'up' | Increase action, which is used to increase or move up a progress control. |
| DOWN | 'down' | Action for decreasing the progress or moving the progress bar downward. |

#### MatchMode

Hot word matching mode executed by the visible voice control.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| EXACT | 'exact' | Exact matching. |
| FUZZY | 'fuzzy' | Fuzzy matching. |

#### ExtremeType

Direction type of the extremum in the progress bar scenario.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| MIN | 'min' | Minimum value. |
| MAX | 'max' | Maximum value. |

#### ControlPosition

Position of the action to be performed.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| LEFT | 'left' | Position on the left of the page. |
| RIGHT | 'right' | Position on the right of the page. |

#### SupportStatus

Status of the visible voice control capability supported by the current application.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| SUPPORTED | 0 | The current application supports visible voice control. |
| FALLBACK_SUPPORTED | 1 | The current application supports only system-level visible voice control. |
| UNSUPPORTED | 2 | The current application does not support visible voice control. |

#### ChangeType

Visible voice control information change type, which is used by the [notifyChange](#notifychange) API to instruct the voice assistant to update information.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| WINDOW_UPDATE | 0 | The window is updated, and the UI content changes, triggering a complete update of the badge and hot words. |
| FOCUS_CHANGE | 1 | The focus changes, and the current focus item is switched. Only the app-level update is triggered. |

#### SupportIntent

Supported control intent names.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| PREVIOUS_PAGE | 'sys.previousPage' | Previous. |
| NEXT_PAGE | 'sys.nextPage' | Next. |
| LEFT_PAGE | 'sys.leftPage' | Page left |
| RIGHT_PAGE | 'sys.rightPage' | Page right |
| PREVIOUS | 'sys.previous' | Previous |
| NEXT | 'sys.next' | Next |
| REMOTE_UP | 'sys.remoteUp' | Moves the remote control upward. |
| REMOTE_DOWN | 'sys.remoteDown' | Moves the remote control downward. |
| REMOTE_LEFT | 'sys.remoteLeft' | Moves the remote control leftward. |
| REMOTE_RIGHT | 'sys.remoteRight' | Moves the remote control rightward. |
| SLIDE_UP | 'sys.slideUp' | Upward. |
| SLIDE_DOWN | 'sys.slideDown' | Downward. |
| SLIDE_LEFT | 'sys.slideLeft' | Leftward. |
| SLIDE_RIGHT | 'sys.slideRight' | Rightward. |

#### ResultCode

Result code of the callback method.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| SUCCESS | 0 | Execution succeeds. |
| FAILURE | 1 | Execution fails. |
| UNSUPPORTED | 2 | Not supported. |

#### VisibleVoiceControlContext

Visible and voice-controllable context information, including the session ID and calling party's package name.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sessionId | string | No | No | Unique identifier of a visible and voice-controllable session, which is allocated by the calling party. |
| bundleName | string | No | No | Package name of the calling party. |

#### Point

Screen coordinate point, which is used to set the ad unit for the visible and voice-controllable execution effect.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | Horizontal coordinate on the screen, in vp. |
| y | number | No | No | Vertical coordinate on the screen, in vp. |

#### ExecParams

Execution parameters of a visible and voice-controllable request. The structure varies according to the scenario type.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| selectedOptions | string | No | Yes | Selected option in the selector scenario. |
| value | number | No | Yes | Value in the progress scenario. |
| percent | number | No | Yes | Percentage in the progress scenario. |
| extreme | [ExtremeType](#extremetype) | No | Yes | Direction of the extreme value in the progress scenario. |

#### HotwordName

Visible and voice-controllable name hot word information.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| label | string | No | No | Displayed name of a hot word, which must be the same as the UI text. |
| aliases | string[] | No | Yes | Alias list of a hot word. If this parameter is not specified, only the label is used for matching. The default value is an empty array. |
| sceneParams | string[] | No | Yes | Scenario parameter of a hot word, which is used to pass the list of options in the selector scenario. For example, the value format in the selector scenario is ["Red", "Blue"]. |

#### HotwordIndex

Information about a visible and sayable badge index hot word.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| startIndex | number | No | No | Start index of a badge. The value must be greater than or equal to 1. |
| endIndex | number | No | No | End index of a badge. The value must be greater than or equal to the value of startIndex. |
| sceneParams | string[] | No | Yes | Scenario parameter of a hot word, which is used to pass the list of options in the selector scenario. |

#### Hotword

Information about a visible and sayable hot word, including the scenario, action, name, badge index, and selection status.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scene | [SceneType](#scenetype) | No | No | Scenario type of a hot word. |
| names | [HotwordName](#hotwordname)[] | No | No | Name list of a hot word. |
| indices | [HotwordIndex](#hotwordindex)[] | No | No | List of badge indexes of a hot word. |
| actions | [ActionType](#actiontype)[] | No | Yes | List of actions supported by a hot word. The default value is an empty array. |
| selected | boolean | No | Yes | Indicates whether the current hot word is selected. The default value is false. - true: The hot word is selected. - false: The hot word is not selected. |

#### VisibleData

Visible and voice-controllable information, including hot words and control intents.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| hotwords | [Hotword](#hotword)[] | No | No | List of visible and voice-controllable hot words. |
| supportIntents | [SupportIntent](#supportintent)[] | No | No | List of supported control intents. |
| focusId | string | No | Yes | Identifier of the current focus item, which is used by the application to determine whether the execution status changes. |

#### CornerMarkInfo

Displays badge information.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| markCount | number | No | No | Number of badges to be displayed. The value must be greater than or equal to 0. When the value of markCount is 0, the voice assistant does not allocate badges, and the application manages the badge display. When the value of markCount is greater than 0, both startIndex and endIndex are mandatory. |
| startIndex | number | No | Yes | Start index of a badge. The value must be greater than or equal to 1. This parameter is mandatory when the value of markCount is greater than 0, and is ignored when the value of markCount is 0. |
| endIndex | number | No | Yes | End index of a badge. The value must be greater than or equal to the value of startIndex. This parameter is mandatory when the value of markCount is greater than 0, and is ignored when the value of markCount is 0. |

#### CornerMarkAllocationResult

Badge allocation result, which is returned by [onAllocateCornerMark](#onallocatecornermark).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| code | [ResultCode](#resultcode) | No | No | Result code of the request. |
| markCount | number | No | No | Indicates the number of badges allocated by the application. The value must be greater than or equal to 0. When the value of this parameter is 0, the application manages the badge display, and the voice assistant does not allocate the index range. |

#### VisibleInfoResult

Query result of visible and sayable information, which is returned by [onGetVisibleInfo](#ongetvisibleinfo).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| code | [ResultCode](#resultcode) | No | No | Result code of the request. |
| visibleData | [VisibleData](#visibledata) | No | No | Indicates the visible and sayable information. |

#### ExecuteNameRequest

Name command executed for visible and sayable information, which is received by [onExecuteName](#onexecutename).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scene | [SceneType](#scenetype) | No | No | Indicates the scenario type of the execution request. |
| action | [ActionType](#actiontype) | No | No | Indicates the action type of the execution request. |
| name | string | No | No | Indicates the name of the hot word to be matched, which is the standardized name (including the standardized alias name). |
| matchMode | [MatchMode](#matchmode) | No | No | Indicates the hot word matching mode. The value can be EXACT (exact match) or FUZZY (fuzzy match). |
| execParams | [ExecParams](#execparams) | No | Yes | Indicates the execution parameter. For example, in the selector scenario, the value is {"selectedOptions": "cool color"}. |
| focusId | string | No | Yes | Indicates the identifier of the current focus item. The application determines whether the execution status changes based on this parameter. |
| soundZone | number | No | Yes | Indicates the voice zone identifier. This parameter is supported only on cars. For a 4-seat vehicle, the value ranges from 1 to 4. For a 6-seat vehicle, the value ranges from 1 to 6. |

#### ExecuteIndexRequest

Indicates the index instruction executed by the visible and voice control. It is received by [onExecuteIndex](#onexecuteindex).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scene | [SceneType](#scenetype) | No | No | Indicates the scenario type of the execution request. |
| action | [ActionType](#actiontype) | No | No | Indicates the action type of the execution request. |
| index | number | No | No | Indicates the index of the badge to be executed, which corresponds to the allocated badge index. |
| execParams | [ExecParams](#execparams) | No | Yes | Indicates the execution parameter. |
| focusId | string | No | Yes | Indicates the identifier of the current focus item. The application determines whether the execution status changes based on this parameter. |
| soundZone | number | No | Yes | Indicates the voice zone identifier. This parameter is supported only on cars. For a 4-seat vehicle, the value ranges from 1 to 4. For a 6-seat vehicle, the value ranges from 1 to 6. The default value is -1. |

#### ExecuteSelectRequest

Indicates the instruction executed by the visible and voice control to select the current focus item. It is received by [onExecuteSelect](#onexecuteselect).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scene | [SceneType](#scenetype) | No | No | Indicates the scenario type of the execution request. |
| action | [ActionType](#actiontype) | No | No | Indicates the type of the action to be performed in the request. |
| execParams | [ExecParams](#execparams) | No | Yes | Indicates the execution parameter. |
| focusId | string | No | Yes | Indicates the identifier of the current focus item. The application determines whether the execution status changes based on this parameter. |
| soundZone | number | No | Yes | Indicates the voice zone identifier. This parameter is supported only on cars. For a 4-seat vehicle, the value ranges from 1 to 4. For a 6-seat vehicle, the value ranges from 1 to 6. The default value is -1. |

#### ExecuteControlRequest

Indicates the intent for performing visual and voice control on the UI, which is received by [onExecuteControl](#onexecutecontrol).

Different from the execution by name/corner badge/selection (using scene+action+execParams to describe the operation), the execution of control is performed through the intent enumeration value to implicitly indicate the scene and action (for example, sys.nextPage implicitly indicates the PAGE scene and NEXT action). Therefore, the scene, action, and execParams fields do not need to be transferred.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| intent | [SupportIntent](#supportintent) | No | No | Indicates the name of the control intent. |
| position | [ControlPosition](#controlposition) | No | Yes | Indicates the control position. If the position is not specified, the control position is not set. |
| focusId | string | No | Yes | Indicates the identifier of the current focus item. The application determines whether the execution status changes based on this parameter. |
| soundZone | number | No | Yes | Indicates the voice zone identifier. This parameter is supported only on cars. For a 4-seat vehicle, the value ranges from 1 to 4. For a 6-seat vehicle, the value ranges from 1 to 6. The default value is -1. |

#### ExecuteResponse

Execution result information, which is returned by [onExecuteName](#onexecutename), [onExecuteIndex](#onexecuteindex), [onExecuteSelect](#onexecuteselect) and [onExecuteControl](#onexecutecontrol).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| code | [ResultCode](#resultcode) | No | No | Result code of the request. |
| speechText | string | No | Yes | Indicates the text to be played. If this parameter is not specified, the default text is used. |
| displayText | string | No | Yes | Indicates the text to be displayed. If this parameter is not specified, the default reply is used. |
| playClickSound | boolean | No | Yes | Indicates whether to play the click sound effect. The default value is false. - true: The click sound effect is played. - false: The click sound effect is not played. |
| playSpeakSound | boolean | No | Yes | Indicates whether to play the voice broadcast sound effect. The default value is false. - true: The voice broadcast sound effect is played. - false: The voice broadcast sound effect is not played. |

#### VisibleVoiceControlCallback

Provides the callback class for visible and voice control, which allows the application to proactively invoke capabilities, including instructing the voice assistant to update visible and voice control information and displaying the execution effect.

**Model restriction**: This class can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

#### constructor

constructor(remoteObject: rpc.IRemoteObject)

Creates a VisibleVoiceControlCallback instance.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| remoteObject | [rpc.IRemoteObject](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-rpc#iremoteobject) | Yes | Indicates the remote object. **Generally, you do not need to manually call this constructor**. The VisibleVoiceControlCallback instance is automatically provided by the system through the [onConnect](#onconnect) callback. You need to manually construct the instance only when you need to customize scenarios or use advanced functions. Before using this API, import the RPC module: import { rpc } from '@kit.IPCKit'; |

#### notifyChange

notifyChange(changeType: ChangeType): Promise<void>

Instructs the voice assistant to update the visible and voice-enabled information. This API is called when the visible and voice-enabled information of an application changes (including hot words and badges).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| changeType | [ChangeType](#changetype) | Yes | Indicates the change type. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

For details, see the example in the following section.

#### showExecuteUi

showExecuteUi(point: Point): Promise<void>

Instructs the voice assistant to display the visible and voice-enabled execution effect at a specified position. This API is called before the visible and voice-enabled information is executed when the system determines that the information can be executed.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| point | [Point](#point) | Yes | Screen coordinates for displaying the visualized voice control effect. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

For details, see the example in the following section.

#### VisibleVoiceControlListener

Abstract class for listening to the visualized voice control service. The voice assistant uses this class to notify the application of events, including the connection status, badge allocation, hot word obtaining, and command execution. The application must use extends to inherit this class and implement all abstract methods. It cannot use implements to implement this class. (The base class depends on the message distribution mechanism, and the implementation takes effect only through inheritance.)

**Model restriction**: This class can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

#### onConnect

abstract onConnect(callback: [VisibleVoiceControlCallback](#visiblevoicecontrolcallback)): void

Called when the voice assistant is connected to the foreground application.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [VisibleVoiceControlCallback](#visiblevoicecontrolcallback) | Yes | Callback object of the visualized voice control service, which is used by the application to proactively invoke the voice assistant capability. |

**Example:**

For details, see the example in the following section.

#### onDisconnect

abstract onDisconnect(): void

Called when all external applications of the visualized voice control service are disconnected, indicating that no external application depends on the service. This API is used to clear the disconnection (including but not limited to removing the badge).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Example:**

For details, see [Example](#example).

#### onGetSupportStatus

abstract onGetSupportStatus(): [SupportStatus](#supportstatus)

Checks whether the current page of the application supports visible voice control.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| [SupportStatus](#supportstatus) | Returns the support status. SUPPORTED indicates that visible voice control is supported. FALLBACK_SUPPORTED indicates that only system-level visible voice control is supported. UNSUPPORTED indicates that visible voice control is not supported. |

**Example:**

For details, see [Example](#example).

#### onAllocateCornerMark

abstract onAllocateCornerMark(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext)): [CornerMarkAllocationResult](#cornermarkallocationresult)

Sets the number of badges to be displayed. The application returns the number of badges to be displayed.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |

**Returns**

| Type | Description |
| --- | --- |
| [CornerMarkAllocationResult](#cornermarkallocationresult) | Returns the badge allocation result, including the result code and the number of badges. |

**Example:**

For details, see Examples.

#### onShowCornerMark

abstract onShowCornerMark(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext), cornerMark: [CornerMarkInfo](#cornermarkinfo)): [ResultCode](#resultcode)

Updates the displayed badges based on the allocated badge range.

If the badge is not required, the badge display is removed. If the same badge value is displayed on the same widget, the badge on the UI does not need to be updated to avoid flickering. When the value of markCount is 0, the application manages the badge display (the UI is automatically refreshed when the UI changes) until the [onHideCornerMark](#onhidecornermark) method is called to hide the badge.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |
| cornerMark | [CornerMarkInfo](#cornermarkinfo) | Yes | Indicates the badge information. |

**Returns**

| Type | Description |
| --- | --- |
| ResultCode | Result code. SUCCESS indicates success, and FAILURE indicates failure. |

**Example:**

For details, see Examples.

#### onHideCornerMark

abstract onHideCornerMark(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext)): [ResultCode](#resultcode)

Hides all badges on the current page.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |

**Returns**

| Type | Description |
| --- | --- |
| ResultCode | Result code. SUCCESS indicates success, and FAILURE indicates failure. |

**Example:**

For details, see the example in the following section.

#### onGetVisibleInfo

abstract onGetVisibleInfo(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext)): [VisibleInfoResult](#visibleinforesult)

Obtains all visible and voice-controllable information of the application.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |

**Returns**

| Type | Description |
| --- | --- |
| [VisibleInfoResult](#visibleinforesult) | Visible and voice-controllable information, including the result code and data. |

**Example:**

For details, see the example in the following section.

#### onExecuteName

abstract onExecuteName(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext), request: [ExecuteNameRequest](#executenamerequest)): [ExecuteResponse](#executeresponse)

Executes a voice command by hot word name. After the voice assistant matches the hot word name based on the user's voice, this API is called to instruct the application to perform the corresponding operation.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |
| request | [ExecuteNameRequest](#executenamerequest) | Yes | Indicates the name execution request. |

**Returns**

| Type | Description |
| --- | --- |
| [ExecuteResponse](#executeresponse) | Promise used to return the result. |

**Example:**

For details, see the example in the following section.

#### onExecuteIndex

abstract onExecuteIndex(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext), request: [ExecuteIndexRequest](#executeindexrequest)): [ExecuteResponse](#executeresponse)

Executes a voice command by badge index. After the voice assistant matches the badge index based on the user's voice, this API is called to instruct the application to perform the corresponding operation.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |
| request | [ExecuteIndexRequest](#executeindexrequest) | Yes | Index execution request. |

**Returns**

| Type | Description |
| --- | --- |
| [ExecuteResponse](#executeresponse) | Promise used to return the result. |

**Example:**

For details, see Examples.

#### onExecuteSelect

abstract onExecuteSelect(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext), request: [ExecuteSelectRequest](#executeselectrequest)): [ExecuteResponse](#executeresponse)

Executes a voice command based on the selected item. This API is applicable to products (such as TVs) that support remote control focus navigation. After the user selects the target item using the arrow keys, the voice command is triggered. The voice assistant uses this API to instruct the application to perform the corresponding operation on the selected item.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |
| request | [ExecuteSelectRequest](#executeselectrequest) | Yes | Selected execution request. |

**Returns**

| Type | Description |
| --- | --- |
| [ExecuteResponse](#executeresponse) | Promise used to return the result. |

**Example:**

For details, see Examples.

#### onExecuteControl

abstract onExecuteControl(context: [VisibleVoiceControlContext](#visiblevoicecontrolcontext), request: [ExecuteControlRequest](#executecontrolrequest)): [ExecuteResponse](#executeresponse)

Executes a control voice command. Different from executing by name, badge, or selection, the control execution uses the intent enumeration value to implicitly indicate the scene and action. Therefore, the scene, action, and execParams fields do not need to be passed.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.AI.VisibleVoiceControl

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [VisibleVoiceControlContext](#visiblevoicecontrolcontext) | Yes | Indicates the context information. |
| request | [ExecuteControlRequest](#executecontrolrequest) | Yes | Indicates the control execution request. |

**Returns**

| Type | Description |
| --- | --- |
| [ExecuteResponse](#executeresponse) | Promise used to return the result. |

**Example:**

For details, see the example below.

#### Example

```
import { visibleVoiceControl } from '@kit.IntentsKit';

// Implementation of the visible voice control listener.
class MyVisibleVoiceControlListener extends visibleVoiceControl.VisibleVoiceControlListener {
  private callback: visibleVoiceControl.VisibleVoiceControlCallback | null = null;

  onConnect(callback: visibleVoiceControl.VisibleVoiceControlCallback): void {
    this.callback = callback;
    console.info('VisibleVoiceControl connected');
  }

  onDisconnect(): void {
    this.callback = null;
    console.info('VisibleVoiceControl disconnected');
  }

  onGetSupportStatus(): visibleVoiceControl.SupportStatus {
    return visibleVoiceControl.SupportStatus.SUPPORTED;
  }

  onAllocateCornerMark(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.CornerMarkAllocationResult {
    // Return the number of controls that need to display badges. The value must be dynamically set based on the number of elements that can be operated by voice on the actual screen.
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      markCount: 5
    };
  }

  onShowCornerMark(context: visibleVoiceControl.VisibleVoiceControlContext,
    cornerMark: visibleVoiceControl.CornerMarkInfo): visibleVoiceControl.ResultCode {
    console.info(`Show corner mark: ${cornerMark.startIndex}-${cornerMark.endIndex}`);
    return visibleVoiceControl.ResultCode.SUCCESS;
  }

  onHideCornerMark(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.ResultCode {
    console.info('Hide corner mark');
    return visibleVoiceControl.ResultCode.SUCCESS;
  }

  onGetVisibleInfo(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.VisibleInfoResult {
    const hotword: visibleVoiceControl.Hotword = {
      scene: visibleVoiceControl.SceneType.VIDEO,
      names: [{ label: 'HD cinema' }, { label: 'Popular movies' }],
      indices: [{ startIndex: 1, endIndex: 2 }]
    };
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      visibleData: {
        hotwords: [hotword],
        supportIntents: [visibleVoiceControl.SupportIntent.NEXT_PAGE]
      }
    };
  }

  onExecuteName(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteNameRequest): visibleVoiceControl.ExecuteResponse {
    console.info(`Execute name: ${request.name}, scene: ${request.scene}, action: ${request.action}`);
    // Display the execution effect before the execution.
    if (this.callback) {
      this.callback.showExecuteUi({ x: 500, y: 800 });
    }
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      speechText: `Playing ${request.name}`,
      playClickSound: true
    };
  }

  onExecuteIndex(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteIndexRequest): visibleVoiceControl.ExecuteResponse {
    console.info(`Execute index: ${request.index}`);
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      playClickSound: true
    };
  }

  onExecuteSelect(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteSelectRequest): visibleVoiceControl.ExecuteResponse {
    console.info('Execute select');
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      playClickSound: true
    };
  }

  onExecuteControl(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteControlRequest): visibleVoiceControl.ExecuteResponse {
    console.info(`Execute control: ${request.intent}`);
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS
    };
  }

  //Notify the voice assistant to update the visible and sayable information when the UI content changes.
  notifyVisibleInfoChange(): void {
    this.callback?.notifyChange(visibleVoiceControl.ChangeType.WINDOW_UPDATE);
  }
}

@Entry
@Component
struct Index {
  pageInfos: NavPathStack = new NavPathStack();
  private listener: MyVisibleVoiceControlListener = new MyVisibleVoiceControlListener();

  build() {
    HdsNavigation(this.pageInfos) {
      HdsNavDestination() {
        Column() {
          Button('pushPath', { stateEffect: true, type: ButtonType.Capsule })
            .onClick(() => {
              this.pageInfos.pushPath({ name: 'pageOne' });
            })
        }
      }
      .titleBar({ content: { title: { mainTitle: 'NavIndex' } } })
      .bindAICallerHelper(this.listener)
    }
  }
}
```
