---
title: "fast_dsp_transform.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-dsp-transform-8h
fileName: fast-kit-fast-dsp-transform-8h
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# fast_dsp_transform.h

#### Overview

This file defines high-performance digital signal processing (DSP) transform functions, including fast Fourier transform (FFT) and inverse fast Fourier transform (IFFT).

**File to include**: <FASTKit/fast_dsp_transform.h>

**Library:** libfast_dsp.so

**System capability**: SystemCapability.FAST.Core

**Since**: 26.0.0

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

#### Summary

#### Type Definitions

| Name | Description |
| --- | --- |
| typedef struct [FAST_FFTConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_fftconfig) [FAST_FFTConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_fftconfig) | Opaque configuration for FFT. |

#### Constants

| Name | Description |
| --- | --- |
| const uint32_t [FAST_MAX_FFT_LOG2N](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_max_fft_log2n) = 16 | Base-2 logarithm of the maximum number of points supported by the FFT The value is **16**, indicating that the maximum number of points is 65,536. |

#### Functions

| Name | Description |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_CreateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_createconfig) (FAST_FFTConfig** config, const uint32_t log2n) | Creates a single-precision FFT configuration object. **log2n** is the base-2 logarithm of the number of FFT points and must satisfy 0 < **log2n** <= [FAST_MAX_FFT_LOG2N](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_max_fft_log2n) (that is, 1 to 16). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_CreateConfigD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_createconfigd) (FAST_FFTConfig** config, const uint32_t log2n) | Creates a double-precision FFT configuration object. **log2n** is the base-2 logarithm of the number of FFT points and must satisfy 0 < **log2n** <= [FAST_MAX_FFT_LOG2N](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_max_fft_log2n) (that is, 1 to 16). |
| void [HMS_FAST_FFT_DestroyConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_destroyconfig) (FAST_FFTConfig* config) | Destroys an FFT configuration object and releases its resources. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_ForwardTransform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_forwardtransform) (FAST_FFTConfig* config, const uint32_t length, const float input[], float outputRe[], float outputIm[]) | Computes the DFT of a single-precision, real-valued time-domain signal. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_ForwardTransformD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_forwardtransformd) (FAST_FFTConfig* config, const uint32_t length, const double input[], double outputRe[], double outputIm[]) | Computes the DFT of a double-precision, real-valued time-domain signal. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_InverseTransform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_inversetransform) (FAST_FFTConfig* config, const uint32_t length, const float inputRe[], const float inputIm[], float output[]) | Computes the inverse DFT of a single-precision, complex-valued frequency-domain sequence. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_InverseTransformD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_inversetransformd) (FAST_FFTConfig* config, const uint32_t length, const double inputRe[], const double inputIm[], double output[]) | Computes the inverse DFT of a double-precision, complex-valued frequency-domain sequence. |
