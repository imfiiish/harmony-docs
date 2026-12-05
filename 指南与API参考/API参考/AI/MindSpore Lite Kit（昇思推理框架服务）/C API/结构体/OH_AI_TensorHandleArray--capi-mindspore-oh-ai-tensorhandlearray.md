---
title: "OH_AI_TensorHandleArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore-oh-ai-tensorhandlearray
fileName: capi-mindspore-oh-ai-tensorhandlearray
lang: cn
section: "指南与API参考 > API参考 > AI > MindSpore Lite Kit（昇思推理框架服务） > C API > 结构体"
updated: "2026-11-30 07:15:20"
---
# OH_AI_TensorHandleArray

```
typedef struct OH_AI_TensorHandleArray {...} OH_AI_TensorHandleArray
```

#### 概述

张量数组结构体，用于存储张量数组指针和张量数组长度。

**起始版本：** 9

**相关模块：** [MindSpore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore)

**所在头文件：** [model.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-model-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| size_t handle_num | 张量数组长度。 |
| [OH_AI_TensorHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mindspore-oh-ai-tensorhandle)* handle_list | 指向张量数组的指针。 |
