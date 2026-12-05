---
title: "OH_AI_CallBackParam"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mindspore-oh-ai-callbackparam
fileName: capi-mindspore-oh-ai-callbackparam
lang: en
section: "Guides and API references > API references > AI > MindSpore Lite Kit > C APIs > Structs"
updated: "2026-12-02 11:53:37"
---
# OH_AI_CallBackParam

```
typedef struct OH_AI_CallBackParam {...} OH_AI_CallBackParam
```

#### Overview

Defines the operator information passed in a callback.

**Since**: 9

**Related module**: [MindSpore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mindspore)

**Header file**: [model.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-model-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* node_name | Operator name. |
| char* node_type | Operator type. |
