---
title: "xeg_control_display_separation.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-control-display-separation
fileName: xengine-kit-xeg-control-display-separation
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:50"
---
# xeg_control_display_separation.h

#### Overview

APIs for the control-display separation feature of XEngine.

**File to include:** <xengine/xeg_control_display_separation.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 26.0.0

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Enums

| Name | Description |
| --- | --- |
| [XEG_ControlDisplaySeparationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_controldisplayseparationstatus) { UNAVAILABLE = 0, AVAILABLE = 1} | Describes the current status information of the control-display separation feature. |

#### Types

| Name | Description |
| --- | --- |
| typedef enum [XEG_ControlDisplaySeparationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_controldisplayseparationstatus) XEG_ControlDisplaySeparationStatus | Describes the current status information of the control-display separation feature. |
| typedef void(*[PFN_HMS_XEG_ControlDisplaySeparationStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_controldisplayseparationstatuscallback)) ([XEG_ControlDisplaySeparationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_controldisplayseparationstatus) status) | Defines the function pointer for the listener for the control-display separation feature. |
| typedef bool(*[PFN_HMS_XEG_SetControlDisplaySeparationStatusListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_setcontroldisplayseparationstatuslistener)) ([PFN_HMS_XEG_ControlDisplaySeparationStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_controldisplayseparationstatuscallback) callback) | Defines the function pointer for setting the globally unique listener for the control-display separation feature. |
| typedef void(*[PFN_HMS_XEG_RemoveControlDisplaySeparationStatusListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_removecontroldisplayseparationstatuslistener)) () | Defines the function pointer for removing the globally unique listener for the control-display separation feature. |
| typedef bool(*[PFN_HMS_XEG_SetControlDisplaySeparationActive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_setcontroldisplayseparationactive)) (bool flag) | Defines the function pointer for setting whether to enable the control-display separation feature. |

#### Functions

| Name | Description |
| --- | --- |
| bool [HMS_XEG_SetControlDisplaySeparationStatusListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_setcontroldisplayseparationstatuslistener)([PFN_HMS_XEG_ControlDisplaySeparationStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_controldisplayseparationstatuscallback) callback) | Sets the globally unique listener for the control-display separation feature. |
| void [HMS_XEG_RemoveControlDisplaySeparationStatusListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_removecontroldisplayseparationstatuslistener)() | Removes the globally unique listener for the control-display separation feature. |
| bool [HMS_XEG_SetControlDisplaySeparationActive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_setcontroldisplayseparationactive)(bool flag) | Sets whether to enable the control-display separation feature. |
