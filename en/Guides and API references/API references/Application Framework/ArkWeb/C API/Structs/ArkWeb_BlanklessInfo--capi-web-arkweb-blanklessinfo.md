---
title: "ArkWeb_BlanklessInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-blanklessinfo
fileName: capi-web-arkweb-blanklessinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:56:34"
---
# ArkWeb_BlanklessInfo

```
typedef struct {...} ArkWeb_BlanklessInfo
```

#### Overview

Describes the first-screen loading prediction information, including the predicted first-screen similarity value, predicted first-screen loading time, and error code. The app uses this information to decide whether to enable the blankless loading frame insertion solution, which reduces the blank screen time by inserting pre-rendered frames during page loading.

**Since**: 20

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [native_interface_arkweb.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-arkweb-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| ArkWeb_BlanklessErrorCode errCode | Error code of blankless loading. The value **0** indicates no error, and a non-zero value indicates the error type. For details, see [ArkWeb_BlanklessErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-error-code-h#arkweb_blanklesserrorcode). |
| double similarity | Similarity of the first screen. The similarity is calculated based on the first screen content of historical loads. The value ranges from [0, 1.0], where **1.0** indicates a complete match. The closer the value is to 1, the higher the similarity. This value has a lagging nature, meaning the similarity of a local load will only be reflected in the next load. It is recommended that the app does not enable the blankless loading frame insertion solution when the similarity is below a specific threshold (for example, 0.33). |
| int32_t loadingTime | Predicted loading duration of the current load, calculated based on the first screen loading duration of historical loads. Unit: ms. The value must be greater than 0. |
