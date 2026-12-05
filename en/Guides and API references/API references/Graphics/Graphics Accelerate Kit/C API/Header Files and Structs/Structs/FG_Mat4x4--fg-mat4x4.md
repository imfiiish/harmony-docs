---
title: "FG_Mat4x4"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4
fileName: fg-mat4x4
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_Mat4x4

#### Overview

Describes a 4x4 matrix in column-major order. In column-major order, matrix elements are traversed by column first in consecutive linear memory addresses.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-base-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float [data](#data) [16U] | One-dimensional array consisting of the element values of a 4x4 matrix in column-major order. \| a11 a12 a13 a14 \| \| a21 a22 a23 a24 \| \| a31 a32 a33 a34 \| \| a41 a42 a43 a44 \| data[16] = {a11, a21, a31, a41, a12, a22, a32, a42, a13, a23, a33, a43, a14, a24, a34, a44} |

#### Struct Member Variable Description

#### data

```
float FG_Mat4x4::data[16U]
```

**Description**

One-dimensional array consisting of the element values of a 4x4 matrix in column-major order.

```
     | a11 a12 a13 a14 |
A  = | a21 a22 a23 a24 |
     | a31 a32 a33 a34 |
     | a41 a42 a43 a44 |
data[16] = {a11, a21, a31, a41, a12, a22, a32, a42, a13, a23, a33, a43, a14, a24, a34, a44}
```
