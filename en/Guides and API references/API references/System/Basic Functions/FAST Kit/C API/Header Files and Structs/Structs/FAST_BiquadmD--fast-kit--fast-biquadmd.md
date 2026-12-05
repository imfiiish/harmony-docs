---
title: "FAST_BiquadmD"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-biquadmd
fileName: fast-kit--fast-biquadmd
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# FAST_BiquadmD

#### Overview

This section defines the data structure for a double-precision, multi-channel, multi-section biquad IIR filter bank.

**System capability:** SystemCapability.FAST.Core

**Since:** 6.1.1(24)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_dsp_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-dsp-common-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t* [activeFilters](#activefilters) | Array of active filter masks. |
| uint8_t [isInitialized](#isinitialized) | Initialization flag. |
| double* [channelGains](#channelgains) | Array of linear gain factors per channel. |
| FAST_BiquadCoefficientsD* [coefficients](#coefficients) | Array of filter coefficients. |
| size_t [maxFrames](#maxframes) | Maximum number of samples processed at a time. |
| size_t [numChannels](#numchannels) | Number of audio or signal channels. |
| size_t [numSections](#numsections) | Number of cascaded biquad sections per channel. |
| FAST_BiquadStateD* [states](#states) | Array of filter states. |

#### Struct Member Variable Description

#### activeFilters

```
uint8_t* FAST_BiquadmD::activeFilters
```

**Description**

Array of active filter masks (size: [numSections](#numsections)). A non-zero value indicates that the filter section is active.

#### channelGains

```
double* FAST_BiquadmD::channelGains
```

**Description**

Array of linear gain factors per channel (size: [numChannels](#numchannels)), used to adjust the gain of the output of each channel.

#### coefficients

```
FAST_BiquadCoefficientsD* FAST_BiquadmD::coefficients
```

**Description**

Array of filter coefficients (size: [numChannels](#numchannels) * [numSections](#numsections)), which stores all filter section coefficients of all channels.

#### isInitialized

```
uint8_t FAST_BiquadmD::isInitialized
```

**Description**

Initialization flag. The value **1** indicates that the struct has been correctly initialized, and the value **0** indicates that the struct has not been initialized.

#### maxFrames

```
size_t FAST_BiquadmD::maxFrames
```

**Description**

Maximum number of samples processed at a time (per channel). The processing length cannot exceed this value.

#### numChannels

```
size_t FAST_BiquadmD::numChannels
```

**Description**

Number of audio or signal channels. The value must be greater than 0.

#### numSections

```
size_t FAST_BiquadmD::numSections
```

**Description**

Number of cascaded biquad sections per channel. The value must be greater than 0.

#### states

```
FAST_BiquadStateD* FAST_BiquadmD::states
```

**Description**

Array of filter states (size: [numChannels](#numchannels) * [numSections](#numsections)), which stores all filter section state variables of all channels.
