---
title: "ArkUI_ScaleOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-scaleoptions
fileName: capi-arkui-nativemodule-arkui-scaleoptions
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_ScaleOptions

```
typedef struct {...} ArkUI_ScaleOptions
```

#### Overview

Defines the scale options for component transition.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_type_visual.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float x | Scale factor along the x-axis. The default value is **1.0**. x > 1: The component is scaled up along the x-axis. 0 < x < 1: The component is scaled down along the x-axis. x < 0: The component is scaled in the reversed direction along the x-axis, with the scale factor being \|x\|. The scaling is performed with **centerX** as the anchor point. Note: when x = 0, the component completely disappears along the x-axis. Pay attention to the impact of this special value when using it. |
| float y | Scale factor along the y-axis. The default value is **1.0**. y > 1: The component is scaled up along the y-axis. 0 < y < 1: The component is scaled down along the y-axis. y < 0: The component is scaled in the reversed direction along the y-axis, with the scale factor being \|y\|. Note: when y = 0, the component completely disappears along the y-axis. Pay attention to the impact of this special value when using it. |
| float z | Scale factor along the z-axis. The default value is **1.0**. In 2D display mode, this parameter does not take effect. |
| float centerX | X-coordinate of the component transformation center point (that is, the anchor point), in percentage. **0** indicates the left edge of the component, **1** indicates the right edge of the component, and **0.5** indicates the horizontal center of the component. The default value is **0.5**. The x-axis scaling effect is performed with this point as the anchor point. Different **centerX** values determine the x-direction position of the scaling anchor point. When the value is **0**, scaling starts from the left edge of the component. When the value is **0.5**, scaling starts from the horizontal center. When the value is **1**, scaling starts from the right edge. |
| float centerY | Y-coordinate of the component transformation center point (that is, the anchor point), in percentage. **0** indicates the top edge of the component, **1** indicates the bottom edge of the component, and **0.5** indicates the vertical center of the component. The default value is **0.5**. The y-axis scaling effect is performed with this point as the anchor point. Different **centerY** values determine the y-direction position of the scaling anchor point. When the value is **0**, scaling starts from the top edge of the component. When the value is **0.5**, scaling starts from the vertical center. When the value is **1**, scaling starts from the bottom edge. |
