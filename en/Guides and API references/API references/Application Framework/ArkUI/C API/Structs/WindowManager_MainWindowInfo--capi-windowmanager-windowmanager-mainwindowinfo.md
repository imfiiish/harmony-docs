---
title: "WindowManager_MainWindowInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-windowmanager-mainwindowinfo
fileName: capi-windowmanager-windowmanager-mainwindowinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# WindowManager_MainWindowInfo

```
typedef struct {...} WindowManager_MainWindowInfo
```

#### Overview

Describes the main window information.

**Since**: 21

**Related module**: [WindowManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager)

**Header file**: [oh_window_comm.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-comm-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t displayId | ID of the display to which the main window belongs. |
| int32_t windowId | ID of the main window. |
| bool showing | Foreground/Background status of the main window. **true** if the main window is in the foreground, **false** otherwise. |
| const char* label | Pointer to the task name of the main window. |
