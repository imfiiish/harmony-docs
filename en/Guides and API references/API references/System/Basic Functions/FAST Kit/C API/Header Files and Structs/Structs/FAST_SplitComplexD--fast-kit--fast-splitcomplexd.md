---
title: "FAST_SplitComplexD"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-splitcomplexd
fileName: fast-kit--fast-splitcomplexd
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# FAST_SplitComplexD

#### Overview

This section defines the data structure of double-precision floating-point complex signals (split format: real and imaginary parts stored separately).

**System capability:** SystemCapability.FAST.Core

**Since:** 6.1.1(24)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_dsp_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-dsp-common-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double* [real](#real) | Pointer to the real part array. |
| double* [imag](#imag) | Pointer to the imaginary part array. |

#### Struct Member Variable Description

#### imag

```
double* FAST_SplitComplexD::imag
```

**Description**

Pointer to the imaginary part array. The array length must be identical to that of the real part array, storing the imaginary data of the complex signal.

#### real

```
double* FAST_SplitComplexD::real
```

**Description**

Pointer to the real part array. The array length must be identical to that of the imaginary part array, storing the real data of the complex signal.
