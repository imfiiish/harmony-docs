---
title: "OH_AI_ShapeInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mindspore-oh-ai-shapeinfo
fileName: capi-mindspore-oh-ai-shapeinfo
lang: en
section: "Guides and API references > API references > AI > MindSpore Lite Kit > C APIs > Structs"
updated: "2026-12-02 11:53:37"
---
# OH_AI_ShapeInfo

```
typedef struct OH_AI_ShapeInfo {...} OH_AI_ShapeInfo
```

#### Overview

Defines the maximum number of shapes. The maximum value reserved is **32**, and the maximum number currently supported is **8**.

**Since**: 9

**Related module**: [MindSpore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mindspore)

**Header file**: [model.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-model-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| size_t shape_num | Dimension array length. |
| int64_t shape[OH_AI_MAX_SHAPE_NUM] | Dimension array. |
