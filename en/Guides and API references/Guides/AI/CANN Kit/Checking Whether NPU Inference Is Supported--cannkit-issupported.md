---
title: "Checking Whether NPU Inference Is Supported"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-issupported
fileName: cannkit-issupported
lang: en
section: "Guides and API references > Guides > AI > CANN Kit"
updated: "2026-12-02 11:46:37"
---
# Checking Whether NPU Inference Is Supported

#### Use Cases

In CANN Kit 4.1.0(11) and later versions, the [HMS_HiAI_GetVersion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiai_getversion) API is provided to check whether the current device supports CANN Kit. Different devices support different capabilities. You can use this API to detect capabilities before using it.

#### Development Procedure

You can call the [HMS_HiAI_GetVersion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiai_getversion) API of CANN Kit to parse the returned version string **hiaiversion A1A2A3.X1X2X3.Y1Y2Y3.Z1Z2Z3** to determine whether the device supports an NPU.

If X1 is 0, the device does not support an NPU and cannot use CANN Kit capabilities.

If X1 is not 0, the device supports an NPU and can use CANN Kit capabilities.

```
#include <hilog/log.h>
// ...
#include "CANNKit/hiai_helper.h"
// ...
    const char *version = HMS_HiAI_GetVersion();
    OH_LOG_INFO(LOG_APP, "version is %{public}s", version);
```
