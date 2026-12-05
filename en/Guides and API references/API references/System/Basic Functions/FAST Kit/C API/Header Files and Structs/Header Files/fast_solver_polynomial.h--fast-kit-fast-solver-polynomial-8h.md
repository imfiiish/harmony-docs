---
title: "fast_solver_polynomial.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-solver-polynomial-8h
fileName: fast-kit-fast-solver-polynomial-8h
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# fast_solver_polynomial.h

#### Overview

This file defines data structures and functions related to the polynomial zero-finder.

**File to include:** <FASTKit/fast_solver_polynomial.h>

**Library:** libfast_solver.so

**System capability:** SystemCapability.FAST.Core

**Since:** 26.0.0

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [FAST_Poly](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-poly) | Defines the data structure for a sparse-format polynomial. |

#### Type Definitions

| Name | Description |
| --- | --- |
| typedef struct [FAST_Poly](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-poly) [FAST_Poly](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_poly) | Defines the data structure for a sparse-format polynomial. |

#### Functions

| Name | Description |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_PolyRoot_ComputeRoots](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_polyroot_computeroots) (const [FAST_Poly](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-poly) *poly, const size_t maxRootCount, double *root, size_t *rootCount) | Computes a specified number of real roots of the polynomial. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_PolyRoot_ComputeSingle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_polyroot_computesingle) (const [FAST_Poly](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-poly) *poly, double *root) | Computes the real root of the polynomial with the largest absolute value. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_PolyRoot_ComputeRootIntervals](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_polyroot_computerootintervals) (const [FAST_Poly](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-poly) *poly, const size_t maxRootCount, double *leftBoundary, double *rightBoundary, size_t *rootCount) | Computes the isolation intervals for a specified number of real roots of a polynomial, outputting the left and right bounds of each real root. |
