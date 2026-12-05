---
title: "ArkUI_PickerIndicatorDivider"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-pickerindicatordivider
fileName: capi-arkui-nativemodule-arkui-pickerindicatordivider
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_PickerIndicatorDivider

```
typedef struct {...} ArkUI_PickerIndicatorDivider
```

#### Overview

Defines the style parameter of the divider-style indicator. This struct supports customizing the stroke width of the divider, color of the divider, and distance between the divider and the container edges. It applies to scenarios where the appearance of the **Picker** control's divider needs to be beautified. You can configure this struct to achieve personalized divider effects, improving the aesthetics of the UI and the user experience.

**Since**: 23

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [picker.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picker-h)

**Sample**: [native_type_sample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeType/native_type_sample)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float strokeWidth | Stroke width of the divider. Default value: **0** Unit: vp Value range: [0, Half the height of the selected item (that is, 20 vp)]. Setting the style parameter for the divider-style indicator fails when **strokeWidth** is less than 0. If **strokeWidth** exceeds half the height of the selected item, **0** is used. Percentages are not supported. |
| uint32_t dividerColor | Color of the divider. Default value: **0** (indicating a fully transparent color, so the divider is invisible) Format requirement: 0xARGB format, for example, **0xFF1122FF**. If no color is set, the default value is used. |
| float startMargin | Distance between the divider and the start edge of the **Picker** container. Default value: **0** Unit: vp Value range: The sum of **startMargin** and **endMargin** must not exceed the width of the **Picker** container. Setting the style parameter for the divider-style indicator fails when the value is less than 0. If the sum of **startMargin** and **endMargin** exceeds the container width, the default value **0** is used. Percentages are not supported. |
| float endMargin | Distance between the divider and the end edge of the **Picker** container. Default value: **0** Unit: vp Value range: The sum of **startMargin** and **endMargin** must not exceed the width of the **Picker** container. Setting the style parameter for the divider-style indicator fails when the value is less than 0. If the sum of **startMargin** and **endMargin** exceeds the container width, the default value **0** is used. Percentages are not supported. |
