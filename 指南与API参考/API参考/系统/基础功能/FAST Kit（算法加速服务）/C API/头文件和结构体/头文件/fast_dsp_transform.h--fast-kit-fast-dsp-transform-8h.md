---
title: "fast_dsp_transform.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast-dsp-transform-8h
fileName: fast-kit-fast-dsp-transform-8h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > FAST Kit（算法加速服务） > C API > 头文件和结构体 > 头文件"
updated: "2026-11-30 07:26:38"
---
# fast_dsp_transform.h

#### 概述

提供高性能数字信号处理（DSP）变换函数，包括FFT（快速傅里叶变换）、IFFT（逆快速傅里叶变换）等。

**引用文件：** <FASTKit/fast_dsp_transform.h>

**库：** libfast_dsp.so

**系统能力：** SystemCapability.FAST.Core

**起始版本：** 26.0.0

**相关模块：** [FAST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast)

#### 汇总

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef struct [FAST_FFTConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_fftconfig) [FAST_FFTConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_fftconfig) | 快速傅里叶变换的不透明配置。 |

#### 常量

| 名称 | 描述 |
| --- | --- |
| const uint32_t [FAST_MAX_FFT_LOG2N](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_max_fft_log2n) = 16 | FFT支持的最大点数对应的以2为底的对数值。值为16，即最大点数为65536。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_CreateConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_createconfig) (FAST_FFTConfig** config, const uint32_t log2n) | 创建单精度FFT配置对象（log2n为FFT点数对应的以2为底的对数值，必须满足0<log2n<=[FAST_MAX_FFT_LOG2N](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_max_fft_log2n)，即1到16）。 |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_CreateConfigD](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_createconfigd) (FAST_FFTConfig** config, const uint32_t log2n) | 创建双精度FFT配置对象（log2n为FFT点数对应的以2为底的对数值，必须满足0<log2n<=[FAST_MAX_FFT_LOG2N](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_max_fft_log2n)，即1到16）。 |
| void [HMS_FAST_FFT_DestroyConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_destroyconfig) (FAST_FFTConfig* config) | 销毁FFT配置对象并释放资源。 |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_ForwardTransform](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_forwardtransform) (FAST_FFTConfig* config, const uint32_t length, const float input[], float outputRe[], float outputIm[]) | 计算单精度实数时域信号的DFT。 |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_ForwardTransformD](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_forwardtransformd) (FAST_FFTConfig* config, const uint32_t length, const double input[], double outputRe[], double outputIm[]) | 计算双精度实数时域信号的DFT。 |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_InverseTransform](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_inversetransform) (FAST_FFTConfig* config, const uint32_t length, const float inputRe[], const float inputIm[], float output[]) | 计算单精度复数频域序列的逆DFT。 |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_FFT_InverseTransformD](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_fft_inversetransformd) (FAST_FFTConfig* config, const uint32_t length, const double inputRe[], const double inputIm[], double output[]) | 计算双精度复数频域序列的逆DFT。 |
