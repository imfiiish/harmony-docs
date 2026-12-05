---
title: "FAST_BiquadState"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-biquadstate
fileName: fast-kit--fast-biquadstate
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# FAST_BiquadState

#### Overview

This section defines the state variables for a single-precision biquad IIR filter section.

**System capability:** SystemCapability.FAST.Core

**Since:** 6.1.1(24)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_dsp_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-dsp-common-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float [d1](#d1) | First delay element (y[n-1]). |
| float [d2](#d2) | Second delay element (y[n-2]). |

#### Struct Member Variable Description

#### d1

```
float FAST_BiquadState::d1
```

**Description**

First delay element, which stores the previous output value y[n-1].

#### d2

```
float FAST_BiquadState::d2
```

**Description**

Second delay element, which stores the two-step previous output value y[n-2].
