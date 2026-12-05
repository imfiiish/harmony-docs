---
title: "HandWrite_HistoricalPoint"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-struct-historicalpoint
fileName: pen-handwrite-struct-historicalpoint
lang: en
section: "Guides and API references > API references > System > Hardware > Pen Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# HandWrite_HistoricalPoint

#### Overview

Defines the struct of historical touch point information.

**System capability:** SystemCapability.Stylus.HandWrite

**Since:** 6.0.0(20)

**Related module:** [HandWrite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c)

**Header file:** [native_handwrite_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-headerfile-declare)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float [x](#x) | X coordinate of the historical touch point relative to the left edge of the touched element, in pixels. |
| float [y](#y) | Y coordinate of the historical touch point relative to the top edge of the touched element, in pixels. |
| int64_t [timeStamp](#timestamp) | Timestamp of the current historical touch point, in nanoseconds. |
| float [force](#force) | Pressure value of the current historical touch point. |

#### Struct Member Variable Description

#### x

```
float HandWrite_HistoricalPoint::x
```

**Description**

X coordinate of the historical touch point relative to the left edge of the touched element, in pixels.

#### y

```
float HandWrite_HistoricalPoint::y
```

**Description**

Y coordinate of the historical touch point relative to the top edge of the touched element, in pixels.

#### timeStamp

```
int64_t HandWrite_HistoricalPoint::timeStamp
```

**Description**

Timestamp of the current historical touch point, in nanoseconds.

#### force

```
float HandWrite_HistoricalPoint::force
```

**Description**

Pressure value of the current historical touch point.
