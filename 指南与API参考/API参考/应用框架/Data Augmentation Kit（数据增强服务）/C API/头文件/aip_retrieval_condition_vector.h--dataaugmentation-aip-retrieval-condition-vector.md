---
title: "aip_retrieval_condition_vector.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-aip-retrieval-condition-vector
fileName: dataaugmentation-aip-retrieval-condition-vector
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Data Augmentation Kit（数据增强服务） > C API > 头文件"
updated: "2026-11-30 07:19:57"
---
# aip_retrieval_condition_vector.h

#### 概述

提供与向量条件相关的接口。

**引用文件：** #include "dataaugmentation/retrieval/aip_retrieval_condition_vector.h"

**库：** libretrieval_ndk.so

**系统能力：** SystemCapability.DataAugmentation.Retrieval

**起始版本：** 6.0.0(20)

**相关模块：** [Retrieval](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval)

#### 汇总

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef struct [OH_Retrieval_SubCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_subcondition) [OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) | 定义向量检索条件，包含检索的字段、检索参数、过滤条件等。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) * [OH_Retrieval_CreateVectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createvectorcondition) () | 创建向量检索条件。 |
| int [OH_Retrieval_DestroyVectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroyvectorcondition) ([OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) *condition) | 销毁通过[OH_Retrieval_CreateVectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createvectorcondition)获得的检索条件。 |
| int [OH_Retrieval_SetVectorRecallLimit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_setvectorrecalllimit) ([OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) *condition, uint32_t limit) | 在检索条件中，设置向量检索结果数量上限。 |
| int [OH_Retrieval_SetSimilarityThreshold](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_setsimilaritythreshold) ([OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) *condition, double threshold) | 在检索条件中，设置向量检索的相似度阈值。 |
