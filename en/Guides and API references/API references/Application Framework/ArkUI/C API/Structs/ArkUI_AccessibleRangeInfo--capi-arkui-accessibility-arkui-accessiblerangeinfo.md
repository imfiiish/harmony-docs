---
title: "ArkUI_AccessibleRangeInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessiblerangeinfo
fileName: capi-arkui-accessibility-arkui-accessiblerangeinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:09"
---
# ArkUI_AccessibleRangeInfo

```
typedef struct {...} ArkUI_AccessibleRangeInfo
```

#### Overview

Represents the range value information of a specific component (such as [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [Rating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating), and [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress)), including the current value, maximum value, and minimum value, for the accessibility service to read and announce to users.

**Since**: 13

**Related module**: [ArkUI_Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility)

**Header file**: [native_interface_accessibility.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-accessibility-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double min | Minimum value of the component. |
| double max | Maximum value of the component. |
| double current | Current value of the component. |
