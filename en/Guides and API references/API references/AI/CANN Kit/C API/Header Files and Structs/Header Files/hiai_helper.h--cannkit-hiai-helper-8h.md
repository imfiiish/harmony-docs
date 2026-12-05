---
title: "hiai_helper.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-hiai-helper-8h
fileName: cannkit-hiai-helper-8h
lang: en
section: "Guides and API references > API references > AI > CANN Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:37"
---
# hiai_helper.h

#### Overview

This file defines APIs for querying the CANN Kit version and checking the model compatibility.

**File to include:** <CANNKit/hiai_helper.h>

**Library:** libhiai_foundation.so

**System capability:** SystemCapability.AI.HiAIFoundation

**Since:** 4.1.0(11)

**Related module:** [CANN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit)

#### Summary

#### Enums

| Name | Description |
| --- | --- |
| [HiAI_Compatibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_compatibility) { HIAI_COMPATIBILITY_COMPATIBLE = 0, HIAI_COMPATIBILITY_INCOMPATIBLE = 1 } | Enumerates the compatibility results of the compiled model. |

#### Functions

| Name | Description |
| --- | --- |
| const char * [HMS_HiAI_GetVersion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiai_getversion) (void) | Obtains the CANN Kit version number. The return value is a string in the format of hiaiversion A1A2A3.X1X2X3.Y1Y2Y3.Z1Z2Z3. The X1 field indicates whether NPU is supported. If X1 is **0**, NPU is not supported. If X1 is not **0**, NPU is supported. |
| [HiAI_Compatibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_compatibility) [HMS_HiAICompatibility_CheckFromFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaicompatibility_checkfromfile) (const char *file) | Queries the compatibility of the compiled model stored in a file. If incompatibility occurs, you are advised to recompile the model. |
| [HiAI_Compatibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_compatibility) [HMS_HiAICompatibility_CheckFromBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaicompatibility_checkfrombuffer) (const void *data, size_t size) | Queries the compatibility of the compiled model stored in memory. If incompatibility occurs, you are advised to recompile the model. |
