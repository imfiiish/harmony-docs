---
title: "FAST_BiquadCoefficients"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-biquadcoefficients
fileName: fast-kit--fast-biquadcoefficients
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:42"
---
# FAST_BiquadCoefficients

#### Overview

This section describes the coefficients for a single-precision biquad IIR filter section (direct form I or II).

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
| float [a1](#a1) | Denominator coefficient for z⁻¹. |
| float [a2](#a2) | Denominator coefficient for z⁻². |
| float [b0](#b0) | Numerator coefficient for z⁰. |
| float [b1](#b1) | Numerator coefficient for z⁻¹. |
| float [b2](#b2) | Numerator coefficient for z⁻². |

#### Struct Member Variable Description

#### a1

```
float FAST_BiquadCoefficients::a1
```

**Description**

Denominator coefficient for z⁻¹.

#### a2

```
float FAST_BiquadCoefficients::a2
```

**Description**

Denominator coefficient for z⁻².

#### b0

```
float FAST_BiquadCoefficients::b0
```

**Description**

Numerator coefficient for z⁰.

#### b1

```
float FAST_BiquadCoefficients::b1
```

**Description**

Numerator coefficient for z⁻¹.

#### b2

```
float FAST_BiquadCoefficients::b2
```

**Description**

Numerator coefficient for z⁻².
