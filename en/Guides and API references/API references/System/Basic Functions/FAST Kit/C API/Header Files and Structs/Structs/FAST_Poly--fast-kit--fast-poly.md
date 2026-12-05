---
title: "FAST_Poly"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-poly
fileName: fast-kit--fast-poly
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# FAST_Poly

#### Overview

This section defines the data structure for a sparse-format polynomial. The polynomial ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/lUYIRKPiQJqhlfDRq8zd3g/en-us_image_0000002828671835.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=4745DD9CAC9E84A5C85F0A8FF18C87C73FD110578C9545A3C15F6E7992C1B497) is represented by a coefficient array **coeff** and an exponent array **pow**, and must be sorted in ascending order of exponents.

**System capability:** SystemCapability.FAST.Core

**Since:** 26.0.0

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_solver_polynomial.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-solver-polynomial-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double * [coeff](#coeff) | Coefficient array of the polynomial. |
| uint32_t * [pow](#pow) | Exponent array of the polynomial. |
| size_t [length](#length) | Number of terms in the polynomial. |

#### Struct Member Variable Description

#### coeff

```
double * FAST_Poly::coeff
```

**Description**

Coefficient array of the polynomial, which corresponds one-to-one to the **pow** array and represents the coefficient value for each corresponding exponent term.

#### length

```
size_t FAST_Poly::length
```

**Description**

Number of terms in a polynomial, that is, the length of the **coeff** and **pow** arrays.

#### pow

```
uint32_t * FAST_Poly::pow
```

**Description**

Exponent array of a polynomial, which corresponds one-to-one to the **coeff** array and must be sorted in ascending order.
