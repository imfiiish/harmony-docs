---
title: "OH_AI_TensorHandleArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mindspore-oh-ai-tensorhandlearray
fileName: capi-mindspore-oh-ai-tensorhandlearray
lang: en
section: "Guides and API references > API references > AI > MindSpore Lite Kit > C APIs > Structs"
updated: "2026-12-02 11:53:37"
---
# OH_AI_TensorHandleArray

```
typedef struct OH_AI_TensorHandleArray {...} OH_AI_TensorHandleArray
```

#### Overview

Defines the tensor array structure, which is used to store the tensor array pointer and tensor array length.

**Since**: 9

**Related module**: [MindSpore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mindspore)

**Header file**: [model.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-model-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| size_t handle_num | Tensor array length. |
| [OH_AI_TensorHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mindspore-oh-ai-tensorhandle)* handle_list | Tensor array pointer. |
