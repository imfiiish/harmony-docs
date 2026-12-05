---
title: "NativeDisplayManager_DisplaysInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaymanager-displaysinfo
fileName: capi-nativedisplaymanager-displaysinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# NativeDisplayManager_DisplaysInfo

```
typedef struct {...} NativeDisplayManager_DisplaysInfo
```

#### Overview

Describes the information about displays of a device with multiple screens.

**Since**: 14

**Related module**: [OH_DisplayManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-displaymanager)

**Header file**: [oh_display_info.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t displaysLength | Number of displays of a device with multiple screens. |
| [NativeDisplayManager_DisplayInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaymanager-displayinfo)* displaysInfo | Pointer to the array of **NativeDisplayManager_DisplayInfo** structs, each containing information about a display. |
