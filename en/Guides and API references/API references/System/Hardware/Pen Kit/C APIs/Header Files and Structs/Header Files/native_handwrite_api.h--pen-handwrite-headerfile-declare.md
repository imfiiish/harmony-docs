---
title: "native_handwrite_api.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-headerfile-declare
fileName: pen-handwrite-headerfile-declare
lang: en
section: "Guides and API references > API references > System > Hardware > Pen Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# native_handwrite_api.h

#### Overview

Declares the handwriting capability.

**Library:** libhandwrite_ndk.z.so

**File to include:** <handwrite/native_handwrite_api.h>

**System capability:** SystemCapability.Stylus.Handwrite

**Since:** 6.0.0(20)

**Related module:** [HandWrite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [HandWrite_HistoricalPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-struct-historicalpoint) | Defines the struct of historical touch point information. |

#### Enums

| Name | Description |
| --- | --- |
| [Handwrite_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c#handwrite_errcode) { E_NO_ERROR = 0, E_PARAMS = 401, E_INNER_ERROR = 1010400001, E_PERMISSION = 201 } | Defines the handwriting error codes. |

#### Functions

| Name | Function |
| --- | --- |
| int32_t [HMS_HandWrite_GetPredictPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c#hms_handwrite_getpredictpoint)(const [HandWrite_HistoricalPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-struct-historicalpoint) *event, int32_t size, float *predictPointX, float *predictPointY) | Obtains the prediction point. |

#### Functions

| Name | Function |
| --- | --- |
| int32_t [HMS_HandWrite_SetRefreshDelayOff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c#hms_handwrite_setrefreshdelayoff)(const char* xcomponentId, const bool enable) | Reduces the stylus writing latency for note-taking apps. |
