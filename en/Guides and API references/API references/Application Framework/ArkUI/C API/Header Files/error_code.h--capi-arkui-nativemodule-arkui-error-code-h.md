---
title: "error_code.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h
fileName: capi-arkui-nativemodule-arkui-error-code-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:59:11"
---
# error_code.h

#### Overview

Enumerates error codes of ArkUI native APIs, which are used to indicate the results or failure causes of API calls.

**File to include:** <arkui/error_code.h>

**Library:** libace_ndk.z.so

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Since:** 12

**Related module:** [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_ErrorCode](#arkui_errorcode) | ArkUI_ErrorCode | Enumerates error codes of ArkUI native APIs, which are used to indicate the results or failure causes of API calls. |

#### Enum Description

#### ArkUI_ErrorCode

```
enum ArkUI_ErrorCode
```

**Description**

Enumerates error codes of ArkUI native APIs, which are used to indicate the results or failure causes of API calls.

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_ERROR_CODE_NO_ERROR = 0 | No error. **Since:** 12 |
| ARKUI_ERROR_CODE_PARAM_INVALID = 401 | Parameter error. **Since:** 12 |
| ARKUI_ERROR_CODE_CAPI_INIT_ERROR = 500 | API initialization error. **Since:** 18 |
| ARKUI_ERROR_CODE_INTERNAL_ERROR = 100001 | Internal error, such as API call failure due to abnormal running environment or operation failure caused by API internal execution errors. **Since:** 15 |
| ARKUI_ERROR_CODE_PARAM_ERROR = 100023 | Parameter error. For details about the error code, see [100023 Parameter Error](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node#section100023-parameter-error). **Since:** 21 |
| ARKUI_ERROR_CODE_XCOMPONENT_STATE_INVALID = 103501 | The **XComponent** is in an invalid or unsupported state. For details about the error code, see [XComponent Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-xcomponent). **Since:** 18 |
| ARKUI_ERROR_CODE_ATTRIBUTE_OR_EVENT_NOT_SUPPORTED = 106102 | The component does not support specific attributes or events. For details about the error code, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event). **Since:** 12 |
| ARKUI_ERROR_CODE_ARKTS_NODE_NOT_SUPPORTED = 106103 | The corresponding operations cannot be performed on the node created by ArkTS. For details about the error code, see [106103 Operation Not Allowed on Nodes Created by ArkTS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node#section106103-operation-not-allowed-on-nodes-created-by-arkts). **Since:** 12 |
| ARKUI_ERROR_CODE_ADAPTER_NOT_BOUND = 106104 | The adapter for lazy loading is not bound to the component. For details about the error code, see [106104 Adapter Not Bound](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nodeadapter#section106104-adapter-not-bound). **Since:** 12 |
| ARKUI_ERROR_CODE_ADAPTER_EXIST = 106105 | The adapter already exists. For details about the error code, see [106105 Adapter Already Exists](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nodeadapter#section106105-adapter-already-exists). **Since:** 12 |
| ARKUI_ERROR_CODE_CHILD_NODE_EXIST = 106106 | Failed to add the adapter because the corresponding node already has a child node. For details about the error code, see [106106 Child Node Exists](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nodeadapter#section106106-child-node-exists). **Since:** 12 |
| ARKUI_ERROR_CODE_NODE_EVENT_PARAM_INDEX_OUT_OF_RANGE = 106107 | The index parameter in the component event exceeds the array length limit. For details about the error code, see [106107 Parameter Index Out of Range in the Component Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nodeadapter#section106107-parameter-index-out-of-range-in-the-component-event). **Since:** 12 |
| ARKUI_ERROR_CODE_NODE_EVENT_PARAM_INVALID = 106108 | The data requested by the caller does not exist in the component event. For details about the error code, see [106108 Data Requested by the Caller Does Not Exist in the Component Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nodeadapter#section106108-data-requested-by-the-caller-does-not-exist-in-the-component-event). **Since:** 12 |
| ARKUI_ERROR_CODE_NODE_EVENT_NO_RETURN = 106109 | The component event does not support return values. For details about the error code, see [106109 Return Value Not Supported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nodeadapter#section106109-return-value-not-supported). **Since:** 12 |
| ARKUI_ERROR_CODE_NODE_UNSUPPORTED_EVENT_TYPE = 106110 | This event type is not supported. For details about the error code, see [106110 Unsupported Event Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nodeadapter#section106110-unsupported-event-type). **Since:** 21 |
| ARKUI_ERROR_CODE_NODE_INDEX_INVALID = 106200 | Invalid index. For details about the error code, see [106200 Invalid Index Value](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router#section106200-invalid-index-value). **Since:** 12 |
| ARKUI_ERROR_CODE_GET_INFO_FAILED = 106201 | Failed to obtain the route navigation information. For details about the error code, see [106201 Failed to Obtain Route Navigation Information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router#section106201-failed-to-obtain-route-navigation-information). **Since:** 12 |
| ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR = 106202 | The buffer size passed is insufficient to accommodate the target data. For details about the error code, see [106202 Buffer Size Not Sufficient to Hold the Target Data](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router#section106202-buffer-size-not-sufficient-to-hold-the-target-data). **Since:** 12 |
| ARKUI_ERROR_CODE_NODE_NOT_ON_MAIN_TREE = 106203 | The passed node is not mounted to the component tree. For details about the error code, see [106203 Passed Node Not Mounted to Component Tree](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node#section106203-passed-node-not-mounted-to-component-tree). **Since:** 15 |
| ARKUI_ERROR_CODE_NODE_ON_INVALID_THREAD = 106204 | Operations on the provided node are not supported on non-UI threads. For details about the error code, see [106204 Operations on the Provided Node Not Supported on Non-UI Threads](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node#section106204-operations-on-the-provided-node-not-supported-on-non-ui-threads). **Since:** 22 |
| ARKUI_ERROR_CODE_FORCE_DARK_CONFIG_INVALID = 106205 | The input parameter for the color inversion capability is incorrect. For details about the error code, see [106205 Color Inversion Capability Configuration Error](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-force-dark#section106205-color-inversion-capability-configuration-error). **Since:** 20 |
| ARKUI_ERROR_CODE_NODE_IS_ADOPTED = 106206 | The node has been accepted as an auxiliary node. For details about the error code, see [106206 The Node Has Been Accepted as an Auxiliary Node](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-adopt#section106206-the-node-has-been-accepted-as-an-auxiliary-node). **Since:** 22 |
| ARKUI_ERROR_CODE_NODE_HAS_PARENT = 106207 | The accepted node already has a parent node. For details about the error code, see [106207 The Auxiliary Node to Accept Has a Parent Node](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-adopt#section106207-the-auxiliary-node-to-accept-has-a-parent-node). **Since:** 22 |
| ARKUI_ERROR_CODE_NODE_CAN_NOT_BE_ADOPTED = 106208 | The node cannot be accepted as an auxiliary node. For details about the error code, see [106208 The Node Cannot Be Accepted as an Auxiliary Node](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-adopt#section106208-the-node-cannot-be-accepted-as-an-auxiliary-node). **Since:** 22 |
| ARKUI_ERROR_CODE_NODE_CAN_NOT_ADOPT_TO = 106209 | The node cannot accept other nodes. For details about the error code, see [106209 The Node Cannot Accept Other Nodes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-adopt#section106209-the-node-cannot-accept-other-nodes). **Since:** 22 |
| ARKUI_ERROR_CODE_NODE_IS_NOT_IN_ADOPTED_CHILDREN = 106210 | The node is not an auxiliary node accepted by the target node. For details about the error code, see [106210 The Node Is Not an Affiliated Node Accepted by the Target Node](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-adopt#section106210-the-node-is-not-an-affiliated-node-accepted-by-the-target-node). **Since:** 22 |
| ARKUI_ERROR_CODE_NO_ATTRIBUTE_FOUND = 106211 | Unable to obtain the attribute because it was not set previously. For details about the error code, see [106211 Attribute Not Found](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-animation#section106211-attribute-not-found). **Since:** 26.0.1 |
| ARKUI_ERROR_CODE_SUB_ANIMATION_INVALID = 106212 | Invalid child animation parameter. For details about the error code, see [106212 Invalid Sub-animation Parameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-animation#section106212-invalid-sub-animation-parameter). **Since:** 26.0.1 |
| ARKUI_ERROR_CODE_ANIMATION_GROUP_NOT_FOUND = 106213 | The specified animation group is not found on [ArkUI_ContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-context8h). For details about the error code, see [106213 Specified Animation Group Not Found on the UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-animation#section106213-specified-animation-group-not-found-on-the-uicontext). **Since:** 26.0.1 |
| ARKUI_ERROR_CODE_ANIMATION_GROUP_REENTRANT_CALL = 106214 | A re-entrant call to the animation group API is detected on the same thread. For details about the error code, see [106214 Re-entrant Call to Animation Group APIs Detected on the Same Thread](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-animation#section106214-re-entrant-call-to-animation-group-apis-detected-on-the-same-thread). **Since:** 26.0.1 |
| ARKUI_ERROR_CODE_ANIMATION_GROUP_INVALID_STATE = 106215 | The animation group is not in the required state for operation. For details about the error code, see [106215 Animation Group Not in the Required State for the Operation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-animation#section106215-animation-group-not-in-the-required-state-for-the-operation). **Since:** 26.0.1 |
| ARKUI_ERROR_CODE_TARGET_NODE_NOT_IN_SAME_CONTEXT = 106216 | The resolved target node does not belong to the UIContext of the context passed in when registering the animation group. For details about the error code, see [106216 Resolved Target Node Not Belong to the UIContext of the Context Passed for Registering the Animation Group](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-animation#section106216-resolved-target-node-not-belong-to-the-uicontext-of-the-context-passed-for-registering-the-animation-group). **Since:** 26.0.1 |
| ARKUI_ERROR_CODE_NOT_CUSTOM_NODE = 106401 | The current node is not a custom node. For details, see [Render Node Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render). **Since:** 20 |
| ARKUI_ERROR_CODE_CHILD_EXISTED = 106402 | The current node already has child nodes. For details, see [Render Node Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render). **Since:** 20 |
| ARKUI_ERROR_CODE_RENDER_PARENT_EXISTED = 106403 | The current render node has a parent component. For details, see [Render Node Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render). **Since:** 20 |
| ARKUI_ERROR_CODE_RENDER_CHILD_NOT_EXIST = 106404 | Corresponding render child node not found. For details, see [Render Node Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render). **Since:** 20 |
| ARKUI_ERROR_CODE_PARAM_OUT_OF_RANGE = 106405 | The parameter value is out of range. For details, see [Render Node Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render). **Since:** 20 |
| ARKUI_ERROR_CODE_RENDER_IS_FROM_FRAME_NODE = 106406 | The current render node is obtained from a [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode). For details about the error code, see [106406 Current Render Node Is Obtained from FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render#section106406-current-render-node-is-obtained-from-framenode). **Since:** 22 |
| ARKUI_ERROR_CODE_RENDER_HAS_INVALID_FRAME_NODE = 106407 | The current render node is obtained from a [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) and the [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) has not been adopted as an affiliated node or has been disposed of. For details about the error code, see [106407 Current Render Node Is Obtained from FrameNode and the FrameNode Is Disposed or No Longer Adopted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render#section106407-current-render-node-is-obtained-from-framenode-and-the-framenode-is-disposed-or-no-longer-adopted). **Since:** 22 |
| ARKUI_ERROR_CODE_RENDER_NOT_ADOPTED_NODE = 106408 | The current node is not in the adopted state. For details about the error code, see [106408 Current Node Is Not in Adopted State](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render#section106408-current-node-is-not-in-adopted-state). **Since:** 22 |
| ARKUI_ERROR_CODE_FOCUS_NON_FOCUSABLE = 150001 | The current node is not focusable. For details about the error code, see [150001 Component Not Focusable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-focus#section150001-component-not-focusable). **Since:** 15 |
| ARKUI_ERROR_CODE_FOCUS_NON_FOCUSABLE_ANCESTOR = 150002 | An ancestor of the current node is not focusable. For details about the error code, see [150002 Ancestor Component Not Focusable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-focus#section150002-ancestor-component-not-focusable). **Since:** 15 |
| ARKUI_ERROR_CODE_FOCUS_NON_EXISTENT = 150003 | The current node does not exist. For details about the error code, see [150003 Component Does Not Exist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-focus#section150003-component-does-not-exist). **Since:** 15 |
| ARKUI_ERROR_CODE_COMPONENT_SNAPSHOT_TIMEOUT = 160002 | Snapshot timed out. For details, see [Snapshot Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-snapshot). **Since:** 15 |
| ARKUI_ERROR_CODE_COMPONENT_SNAPSHOT_MODE_NOT_SUPPORTED = 160003 | The color space or dynamic range mode set in the snapshot options is not supported. For details about the error code, see [Snapshot Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-snapshot). **Since:** 23 |
| ARKUI_ERROR_CODE_COMPONENT_SNAPSHOT_AUTO_NOT_SUPPORTED = 160004 | The **isAuto** parameter corresponding to the color space or dynamic range mode cannot be set to **true** for offscreen node snapshots. For details about the error code, see [Snapshot Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-snapshot). **Since:** 23 |
| ARKUI_ERROR_CODE_NON_SCROLLABLE_CONTAINER = 180001 | The component is not a scrollable container. For details about the error code, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event). **Since:** 12 |
| ARKUI_ERROR_CODE_BUFFER_SIZE_NOT_ENOUGH = 180002 | The buffer is not large enough. For details about the error code, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event). **Since:** 12 |
| ARKUI_ERROR_CODE_NOT_CLONED_POINTER_EVENT = 180003 | The event is not a cloned event. For details about the error code, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event). **Since:** 15 |
| ARKUI_ERROR_CODE_POST_CLONED_COMPONENT_STATUS_ABNORMAL = 180004 | The component status is abnormal. For details about the error code, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event). **Since:** 15 |
| ARKUI_ERROR_CODE_POST_CLONED_NO_COMPONENT_HIT_TO_RESPOND_TO_THE_EVENT = 180005 | No component hit to respond to the event. For details about the error code, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event). **Since:** 15 |
| ARKUI_ERROR_INPUT_EVENT_TYPE_NOT_SUPPORTED = 180006 | Input event type not supported. **Since:** 20 |
| ARKUI_ERROR_CODE_INVALID_STYLED_STRING = 180101 | Invalid styled string. For details, see [Styled String Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-styled-string). **Since:** 14 |
| ARKUI_ERROR_CODE_UI_CONTEXT_INVALID = 190001 | Invalid UIContext object. For details about the error code, see [UI Context Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-uicontext). **Since:** 18 |
| ARKUI_ERROR_CODE_CALLBACK_INVALID = 190002 | Invalid callback function. For details about the error code, see [UI Context Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-uicontext). **Since:** 18 |
| ARKUI_ERROR_CODE_RECOGNIZER_TYPE_NOT_SUPPORTED = 180102 | The gesture recognizer type is not supported. For details about the error code, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event). **Since:** 18 |
| ARKUI_ERROR_CODE_DRAG_DROP_OPERATION_NOT_ALLOWED = 190004 | The requested operation is not allowed in the current drag and drop event processing phase. For details about the error code, see [Drag Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drag-event). **Since:** 19 |
| ARKUI_ERROR_CODE_DIALOG_NODE_MOUNT_FAILURE = 103306 | The node fails to be mounted, so the dialog box cannot be opened. For details about the error code, see [Popup Window Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-promptaction). **Since:** 26.0.1 |
| ARKUI_ERROR_CODE_DIALOG_SUBWINDOW_CREATE_FAILURE = 103308 | The child window fails to be created, so the dialog box cannot be opened. For details about the error code, see [Popup Window Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-promptaction). **Since:** 26.0.1 |
