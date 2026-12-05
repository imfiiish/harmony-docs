---
title: "HMS_FAST_SortData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--hms-fast-sortdata
fileName: fast-kit--hms-fast-sortdata
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > FAST Kit（算法加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:26:38"
---
# HMS_FAST_SortData

#### 概述

描述待排序的连续内存数据块。

**系统能力：** SystemCapability.FAST.Core

**起始版本：** 26.0.0

**相关模块：** [FAST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast)

**所在头文件：** [fast_utils_algorithm.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast-utils-algorithm-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| size_t [sizeOf](#sizeof) | 连续内存容器中单个元素的大小。 |
| size_t [length](#length) | 连续内存容器中的元素个数。 |
| [HMS_FAST_SortElementPtr](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortelementptr) [data](#data) | 指向待排序的连续内存起始地址的指针。 |

#### 结构体成员变量说明

#### sizeOf

```
size_t HMS_FAST_SortData::sizeOf
```

**描述**

data所指向的连续内存容器中单个元素的大小。

#### length

```
size_t HMS_FAST_SortData::length
```

**描述**

data所指向的连续内存容器中的元素个数。

#### data

```
HMS_FAST_SortElementPtr HMS_FAST_SortData::data
```

**描述**

指向待排序的连续内存起始地址的指针。
