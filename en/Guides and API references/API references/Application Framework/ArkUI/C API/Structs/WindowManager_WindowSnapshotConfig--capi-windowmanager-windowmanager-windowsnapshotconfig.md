---
title: "WindowManager_WindowSnapshotConfig"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-windowmanager-windowsnapshotconfig
fileName: capi-windowmanager-windowmanager-windowsnapshotconfig
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# WindowManager_WindowSnapshotConfig

```
typedef struct {...} WindowManager_WindowSnapshotConfig
```

#### Overview

Describes the configuration of the main window screenshot.

**Since**: 21

**Related module**: [WindowManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager)

**Header file**: [oh_window_comm.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-comm-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool useCache | Whether the existing screenshot of the main window should be used. The default value is **true**. When it is set to **true**, the system uses the existing screenshot of the main window, or captures the latest screenshot if no existing screenshot is saved. When it is set to **false**, the system captures the latest screenshot of the main window. |
