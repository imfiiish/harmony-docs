---
title: "oh_window_comm.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-comm-h
fileName: capi-oh-window-comm-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:59:09"
---
# oh_window_comm.h

#### Overview

The file declares the common enums and definitions of the window manager.

**File to include**: <window_manager/oh_window_comm.h>

**Library**: libnative_window_manager.so

**System capability**: SystemCapability.Window.SessionManager

**Since**: 12

**Related module**: [WindowManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [WindowManager_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-rect) | WindowManager_Rect | Describes the window rectangle, including the window position, width, and height. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-struct) | OH_PixelmapNative | Describes the pixel image information. |
| [WindowManager_WindowProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-windowproperties) | WindowManager_WindowProperties | Describes the window properties. |
| [WindowManager_AvoidArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-avoidarea) | WindowManager_AvoidArea | Describes the avoid area. |
| [WindowManager_MainWindowInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-windowmanager-mainwindowinfo) | WindowManager_MainWindowInfo | Describes the main window information. |
| [WindowManager_WindowSnapshotConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-windowmanager-windowsnapshotconfig) | WindowManager_WindowSnapshotConfig | Describes the configuration of the main window screenshot. |
| [OH_WindowManager_FrameMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-oh-windowmanager-framemetrics) | OH_WindowManager_FrameMetrics | Defines a frame metric data object. |
| [OH_WindowManager_DensityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-oh-windowmanager-densityinfo) | OH_WindowManager_DensityInfo | Defines window scale factor information, including the scale factors of the system display size, system default display size, and custom display size. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [WindowManager_ErrorCode](#windowmanager_errorcode) | WindowManager_ErrorCode | Enumerates the status codes returned by the window manager interface. |
| [WindowManager_AvoidAreaType](#windowmanager_avoidareatype) | WindowManager_AvoidAreaType | Enumerates the avoid area types. |
| [WindowManager_WindowType](#windowmanager_windowtype) | WindowManager_WindowType | Enumerates the window types. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_WindowManager_FrameMetricsMeasuredCallback)(int32_t windowId, const OH_WindowManager_FrameMetrics* metrics)](#oh_windowmanager_framemetricsmeasuredcallback) | OH_WindowManager_FrameMetricsMeasuredCallback | Callback for frame metrics. |
| [typedef void (*OH_WindowManager_DensityInfoCallback)(int32_t windowId, const OH_WindowManager_DensityInfo* info)](#oh_windowmanager_densityinfocallback) | OH_WindowManager_DensityInfoCallback | Callback for the window scale factor information. |

#### Enum Description

#### WindowManager_ErrorCode

```
enum WindowManager_ErrorCode
```

**Description**

Enumerates the status codes returned by the window manager interface.

**Since**: 12

| Enum Item | Description |
| --- | --- |
| OK = 0 | Operation successful. |
| WINDOW_MANAGER_ERRORCODE_NO_PERMISSION = 201 | No permission. **Since**: 15 |
| WINDOW_MANAGER_ERRORCODE_INVALID_PARAM = 401 | Invalid parameter. **Since**: 15 |
| WINDOW_MANAGER_ERRORCODE_DEVICE_NOT_SUPPORTED = 801 | Not supported by the device. **Since**: 15 |
| INVAILD_WINDOW_ID = 1000 | Invalid window ID. |
| INVALID_WINDOW_ID = INVAILD_WINDOW_ID | Invalid window ID. **Since:** 26.0.0 |
| SERVICE_ERROR = 2000 | Service error. |
| WINDOW_MANAGER_ERRORCODE_STATE_ABNORMAL = 1300002 | Abnormal window status. **Since**: 15 |
| WINDOW_MANAGER_ERRORCODE_SYSTEM_ABNORMAL = 1300003 | Abnormal window manager service. **Since**: 15 |
| WINDOW_MANAGER_ERRORCODE_PIP_DESTROY_FAILED = 1300011 | Failed to destroy the PiP window. **Since**: 20 |
| WINDOW_MANAGER_ERRORCODE_PIP_STATE_ABNORMAL = 1300012 | Abnormal PiP status. **Since**: 20 |
| WINDOW_MANAGER_ERRORCODE_PIP_CREATE_FAILED = 1300013 | Failed to create the PiP window. **Since**: 20 |
| WINDOW_MANAGER_ERRORCODE_PIP_INTERNAL_ERROR = 1300014 | An internal error occurs in PiP. Possible causes: 1. The window on which the PiP feature depends is abnormal. For example, the window is empty. 2. The PiP controller is abnormal. **Since**: 20 |
| WINDOW_MANAGER_ERRORCODE_PIP_REPEATED_OPERATION = 1300015 | Repeated PiP operation. **Since**: 20 |
| WINDOW_MANAGER_ERRORCODE_INCORRECT_PARAM = 1300016 | Incorrect parameter. Possible causes: 1. The parameter value range is invalid. 2. The number of parameters is invalid. 3. The parameter type is invalid. **Since**: 20 |

#### WindowManager_AvoidAreaType

```
enum WindowManager_AvoidAreaType
```

**Description**

Enumerates the avoid area types.

**Since**: 15

| Enum Item | Description |
| --- | --- |
| WINDOW_MANAGER_AVOID_AREA_TYPE_SYSTEM = 0 | System avoid area. |
| WINDOW_MANAGER_AVOID_AREA_TYPE_CUTOUT = 1 | Cutout area. |
| WINDOW_MANAGER_AVOID_AREA_TYPE_SYSTEM_GESTURE = 2 | System gesture area. |
| WINDOW_MANAGER_AVOID_AREA_TYPE_KEYBOARD = 3 | Keyboard area. |
| WINDOW_MANAGER_AVOID_AREA_TYPE_NAVIGATION_INDICATOR = 4 | Navigation bar area. |

#### WindowManager_WindowType

```
enum WindowManager_WindowType
```

**Description**

Enumerates the window types.

**Since**: 15

| Enum Item | Description |
| --- | --- |
| WINDOW_MANAGER_WINDOW_TYPE_APP = 0 | Child window. |
| WINDOW_MANAGER_WINDOW_TYPE_MAIN = 1 | Main window. |
| WINDOW_MANAGER_WINDOW_TYPE_FLOAT = 8 | Global floating window. |
| WINDOW_MANAGER_WINDOW_TYPE_DIALOG = 16 | Modal window. |

#### Function Description

#### OH_WindowManager_FrameMetricsMeasuredCallback()

```
typedef void (*OH_WindowManager_FrameMetricsMeasuredCallback)(
    int32_t windowId, const OH_WindowManager_FrameMetrics* metrics)
```

**Description**

Callback for frame metrics.

**Since:** 26.0.0

#### OH_WindowManager_DensityInfoCallback()

```
typedef void (*OH_WindowManager_DensityInfoCallback)(int32_t windowId, const OH_WindowManager_DensityInfo* info)
```

**Description**

Callback for the window scale factor information.

**Since:** 24
