---
title: "FAST_Poly"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-poly
fileName: fast-kit--fast-poly
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > FAST Kit（算法加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:26:38"
---
# FAST_Poly

#### 概述

定义稀疏格式多项式的数据结构。多项式![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/RU6n--ELTXmZctxDpoR1mA/zh-cn_image_0000002826514481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121254Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D4B7C28197DB4532B99C83B40CA47A4DD851ED89073631CA46305E96D55404C)由系数数组coeff和指数数组pow共同描述，且需按指数升序排列。

**系统能力：** SystemCapability.FAST.Core

**起始版本：** 26.0.0

**相关模块：** [FAST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast)

**所在头文件：** [fast_solver_polynomial.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast-solver-polynomial-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| double * [coeff](#coeff) | 多项式的系数数组。 |
| uint32_t * [pow](#pow) | 多项式的指数数组。 |
| size_t [length](#length) | 多项式的项数。 |

#### 结构体成员变量说明

#### coeff

```
double * FAST_Poly::coeff
```

**描述**

多项式的系数数组，与pow数组一一对应，表示对应指数项的系数值。

#### length

```
size_t FAST_Poly::length
```

**描述**

多项式的项数，即coeff和pow数组的长度。

#### pow

```
uint32_t * FAST_Poly::pow
```

**描述**

多项式的指数数组，与coeff数组一一对应，且需按指数升序排列。
