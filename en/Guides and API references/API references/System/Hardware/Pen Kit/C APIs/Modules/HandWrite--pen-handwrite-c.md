---
title: "HandWrite"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c
fileName: pen-handwrite-c
lang: en
section: "Guides and API references > API references > System > Hardware > Pen Kit > C APIs > Modules"
updated: "2026-12-02 12:02:20"
---
# HandWrite

#### Overview

This module provides the handwriting capability.

**System capability:** SystemCapability.Stylus.Handwrite

**Since:** 6.0.0(20)

#### Summary

#### Files

| Name | Description |
| --- | --- |
| [native_handwrite_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-headerfile-declare) | Declares the handwriting capability. |

#### Structs

| Name | Description |
| --- | --- |
| struct [HandWrite_HistoricalPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-struct-historicalpoint) | Defines the struct of historical touch point information. |

#### Enums

| Name | Description |
| --- | --- |
| [Handwrite_ErrCode](#handwrite_errcode) { E_NO_ERROR = 0, E_PARAMS = 401, E_INNER_ERROR = 1010400001, E_PERMISSION = 201 } | Defines the handwriting error codes. |

#### Functions

| Name | Function |
| --- | --- |
| int32_t [HMS_HandWrite_GetPredictPoint](#hms_handwrite_getpredictpoint)(const [HandWrite_HistoricalPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-struct-historicalpoint)* event, int32_t size, float *predictPointX, float *predictPointY) | Obtains the prediction point. |

#### Functions

| Name | Function |
| --- | --- |
| int32_t [HMS_HandWrite_SetRefreshDelayOff](#hms_handwrite_setrefreshdelayoff)(const char* xcomponentId, const bool enable) | Reduces the stylus writing latency. |

#### Enumeration Type Description

#### Handwrite_ErrCode

```
enum Handwrite_ErrCode
```

**Description**

Defines the handwriting error codes.

**Since:** 6.0.0(20)

| Enumerated Value | Description |
| --- | --- |
| E_NO_ERROR = 0 | Operation success. |
| E_PARAMS = 401 | Invalid input parameter. |
| E_INNER_ERROR = 1010400001 | Internal system error. Related resources fail to be loaded. |
| E_PERMISSION = 201 | Permission verification failed. **Since:** 26.0.0 |

#### Function Description

#### HMS_HandWrite_GetPredictPoint()

```
int32_t HMS_HandWrite_GetPredictPoint(const HandWrite_HistoricalPoint* event,
    int32_t size, float *predictPointX, float *predictPointY)
```

**Description**

Obtains the prediction point.

**Since:** 6.0.0(20)

| Name | Description |
| --- | --- |
| event | Input historical points. |
| size | Number of historical points. |
| predictPointX | Pointer used to store the X coordinate of the prediction point. |
| predictPointY | Pointer used to store the Y coordinate of the prediction point. |

**Returns:** handwriting error code (HandWrite_ErrCode)

**E_NO_ERROR 0**: Operation success.

**E_PARAMS 401**: Invalid input parameter.

**E_INNER_ERROR 1010400001**: Internal system error. Related resources fail to be loaded.

#### Function Description

#### HMS_HandWrite_SetRefreshDelayOff()

```
int32_t HMS_HandWrite_SetRefreshDelayOff(const char* xcomponentId, const bool enable)
```

**Description**

Reduces the stylus writing latency for note-taking apps.

**Since:** 26.0.0

| Name | Description |
| --- | --- |
| xcomponentId | ID of the custom component. |
| enable | Whether to enable or disable the acceleration function. |

**Returns:** handwriting error code (HandWrite_ErrCode)

**E_NO_ERROR 0**: Operation success.

**E_PERMISSION 201**: Permission verification failed.

**E_INNER_ERROR 1010400001**: Internal system error. Related resources fail to be loaded.
