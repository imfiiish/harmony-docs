---
title: "OH_AVRecorder_Range"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-oh-avrecorder-range
fileName: capi-avrecorder-oh-avrecorder-range
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:27"
---
# OH_AVRecorder_Range

```
typedef struct OH_AVRecorder_Range {...} OH_AVRecorder_Range
```

#### Overview

Defines the value range of AVRecorder parameters (such as the bit rate and frame rate) to limit the configurable range of recording parameters. You can use the [OH_AVRecorder_GetAvailableEncoder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-h#oh_avrecorder_getavailableencoder) API to obtain the value range of encoder parameters and set the parameter values within the range from **min** to **max** to ensure that the configuration is valid.

**Since**: 18

**Related module**: [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder)

**Header file**: [avrecorder_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t min | Minimum value of an AVRecorder parameter. The unit is the same as that of the described parameter. |
| int32_t max | Maximum value of an AVRecorder parameter. The unit is the same as that of the described parameter. |
