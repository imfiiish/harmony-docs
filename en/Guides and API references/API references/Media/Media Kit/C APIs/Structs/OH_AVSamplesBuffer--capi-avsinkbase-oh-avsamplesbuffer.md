---
title: "OH_AVSamplesBuffer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avsinkbase-oh-avsamplesbuffer
fileName: capi-avsinkbase-oh-avsamplesbuffer
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# OH_AVSamplesBuffer

```
typedef struct OH_AVSamplesBuffer OH_AVSamplesBuffer
```

#### Overview

Describes the input data of the LowPowerAVSink. After receiving the **DataNeeded** callback, the app must pack data into an **OH_AVSamplesBuffer** instance and pass it to the corresponding LowPowerAVSink.

**Since**: 20

**Related module**: [AVSinkBase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avsinkbase)

**Header file**: [lowpower_avsink_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-lowpower-avsink-base-h)
