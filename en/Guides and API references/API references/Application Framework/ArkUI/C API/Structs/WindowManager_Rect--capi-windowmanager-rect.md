---
title: "WindowManager_Rect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager-rect
fileName: capi-windowmanager-rect
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# WindowManager_Rect

```
typedef struct {...} WindowManager_Rect
```

#### Overview

Describes the window rectangle, including the window position, width, and height.

**Since**: 15

**Related module**: [WindowManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager)

**Header file**: [oh_window_comm.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-comm-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t posX | X-coordinate of the window, in px. The value is an integer. |
| int32_t posY | Y-coordinate of the window, in px. The value is an integer. |
| uint32_t width | Window width, in px. The value is an integer. |
| uint32_t height | Window height, in px. The value is an integer. |
