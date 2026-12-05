---
title: "FAST_BiquadCoefficientsD"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-biquadcoefficientsd
fileName: fast-kit--fast-biquadcoefficientsd
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# FAST_BiquadCoefficientsD

#### Overview

This section defines the coefficients for a double-precision biquad IIR filter section (direct form I or II).

Transfer function: H(z) = (b0 + b1z⁻¹ + b2z⁻²) / (1 + a1z⁻¹ + a2z⁻²).

**1** in the denominator is actually the result of normalizing coefficient **a0**.

**System capability:** SystemCapability.FAST.Core

**Since:** 6.1.1(24)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_dsp_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-dsp-common-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double [a1](#a1) | Denominator coefficient for z⁻¹. |
| double [a2](#a2) | Denominator coefficient for z⁻². |
| double [b0](#b0) | Numerator coefficient for z⁰. |
| double [b1](#b1) | Numerator coefficient for z⁻¹. |
| double [b2](#b2) | Numerator coefficient for z⁻². |

#### Struct Member Variable Description

#### a1

```
double FAST_BiquadCoefficientsD::a1
```

**Description**

Denominator coefficient for z⁻¹.

#### a2

```
double FAST_BiquadCoefficientsD::a2
```

**Description**

Denominator coefficient for z⁻².

#### b0

```
double FAST_BiquadCoefficientsD::b0
```

**Description**

Numerator coefficient for z⁰.

#### b1

```
double FAST_BiquadCoefficientsD::b1
```

**Description**

Numerator coefficient for z⁻¹.

#### b2

```
double FAST_BiquadCoefficientsD::b2
```

**Description**

Numerator coefficient for z⁻².
