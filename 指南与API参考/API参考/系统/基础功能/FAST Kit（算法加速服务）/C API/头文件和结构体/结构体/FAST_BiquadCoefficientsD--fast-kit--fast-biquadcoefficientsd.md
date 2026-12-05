---
title: "FAST_BiquadCoefficientsD"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-biquadcoefficientsd
fileName: fast-kit--fast-biquadcoefficientsd
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > FAST Kit（算法加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:26:37"
---
# FAST_BiquadCoefficientsD

#### 概述

定义双精度二阶（biquad）IIR滤波器节的系数（直接I型或II型）。

传递函数：H(z) = (b0 + b1z⁻¹ + b2z⁻²) / (1 + a1z⁻¹ + a2z⁻²)

分母中的1实际上为系数a0归一化后的结果。

**系统能力：** SystemCapability.FAST.Core

**起始版本：** 6.1.1(24)

**相关模块：** [FAST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast)

**所在头文件：** [fast_dsp_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast-dsp-common-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| double [a1](#a1) | z⁻¹ 分母系数。 |
| double [a2](#a2) | z⁻² 分母系数。 |
| double [b0](#b0) | z⁰ 分子系数。 |
| double [b1](#b1) | z⁻¹ 分子系数。 |
| double [b2](#b2) | z⁻² 分子系数。 |

#### 结构体成员变量说明

#### a1

```
double FAST_BiquadCoefficientsD::a1
```

**描述**

z⁻¹ 分母系数。

#### a2

```
double FAST_BiquadCoefficientsD::a2
```

**描述**

z⁻² 分母系数。

#### b0

```
double FAST_BiquadCoefficientsD::b0
```

**描述**

z⁰ 分子系数。

#### b1

```
double FAST_BiquadCoefficientsD::b1
```

**描述**

z⁻¹ 分子系数。

#### b2

```
double FAST_BiquadCoefficientsD::b2
```

**描述**

z⁻² 分子系数。
