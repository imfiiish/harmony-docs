---
title: "FAST_BiquadStateD"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-biquadstated
fileName: fast-kit--fast-biquadstated
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# FAST_BiquadStateD

#### Overview

This section defines the state variables for a double-precision biquad IIR filter section.

**System capability:** SystemCapability.FAST.Core

**Since:** 6.1.1(24)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_dsp_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-dsp-common-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double [d1](#d1) | First delay element (y[n-1]). |
| double [d2](#d2) | Second delay element (y[n-2]). |

#### Struct Member Variable Description

#### d1

```
double FAST_BiquadStateD::d1
```

**Description**

First delay element, which stores the previous output value y[n-1].

#### d2

```
double FAST_BiquadStateD::d2
```

**Description**

Second delay element, which stores the two-step previous output value y[n-2].
