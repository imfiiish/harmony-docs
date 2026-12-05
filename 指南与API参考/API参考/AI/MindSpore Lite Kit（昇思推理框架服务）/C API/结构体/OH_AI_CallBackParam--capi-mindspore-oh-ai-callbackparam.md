---
title: "OH_AI_CallBackParam"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore-oh-ai-callbackparam
fileName: capi-mindspore-oh-ai-callbackparam
lang: cn
section: "指南与API参考 > API参考 > AI > MindSpore Lite Kit（昇思推理框架服务） > C API > 结构体"
updated: "2026-11-30 07:15:20"
---
# OH_AI_CallBackParam

```
typedef struct OH_AI_CallBackParam {...} OH_AI_CallBackParam
```

#### 概述

回调函数中传入的算子信息。

**起始版本：** 9

**相关模块：** [MindSpore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore)

**所在头文件：** [model.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-model-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* node_name | 算子名称。 |
| char* node_type | 算子类型。 |
