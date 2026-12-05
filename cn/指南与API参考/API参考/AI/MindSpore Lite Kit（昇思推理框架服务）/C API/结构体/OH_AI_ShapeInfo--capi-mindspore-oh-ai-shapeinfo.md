---
title: "OH_AI_ShapeInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore-oh-ai-shapeinfo
fileName: capi-mindspore-oh-ai-shapeinfo
lang: cn
section: "指南与API参考 > API参考 > AI > MindSpore Lite Kit（昇思推理框架服务） > C API > 结构体"
updated: "2026-11-30 07:15:20"
---
# OH_AI_ShapeInfo

```
typedef struct OH_AI_ShapeInfo {...} OH_AI_ShapeInfo
```

#### 概述

形状维度大小，预留最大维度是32，当前实际支持的最大维度是8。

**起始版本：** 9

**相关模块：** [MindSpore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore)

**所在头文件：** [model.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-model-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| size_t shape_num | 维度数组长度。 |
| int64_t shape[OH_AI_MAX_SHAPE_NUM] | 维度数组。 |
