---
title: "fast_solver_polynomial.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast-solver-polynomial-8h
fileName: fast-kit-fast-solver-polynomial-8h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > FAST Kit（算法加速服务） > C API > 头文件和结构体 > 头文件"
updated: "2026-11-30 07:26:38"
---
# fast_solver_polynomial.h

#### 概述

多项式零点求解器相关数据结构及函数定义。

**引用文件：** <FASTKit/fast_solver_polynomial.h>

**库：** libfast_solver.so

**系统能力：** SystemCapability.FAST.Core

**起始版本：** 26.0.0

**相关模块：** [FAST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast)

#### 汇总

#### 结构体

| 名称 | 描述 |
| --- | --- |
| struct [FAST_Poly](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-poly) | 定义稀疏格式多项式的数据结构。 |

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef struct [FAST_Poly](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-poly) [FAST_Poly](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_poly) | 定义稀疏格式多项式的数据结构。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_PolyRoot_ComputeRoots](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_polyroot_computeroots) (const [FAST_Poly](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-poly) *poly, const size_t maxRootCount, double *root, size_t *rootCount) | 计算多项式的给定数量的实根。 |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_PolyRoot_ComputeSingle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_polyroot_computesingle) (const [FAST_Poly](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-poly) *poly, double *root) | 计算多项式的绝对值最大的实根。 |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_PolyRoot_ComputeRootIntervals](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_polyroot_computerootintervals) (const [FAST_Poly](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-poly) *poly, const size_t maxRootCount, double *leftBoundary, double *rightBoundary, size_t *rootCount) | 计算多项式给定数量的实根的隔离区间，输出每个实根的左右边界。 |
