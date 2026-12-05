---
title: "ArkUI_PickerIndicatorBackground"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-pickerindicatorbackground
fileName: capi-arkui-nativemodule-arkui-pickerindicatorbackground
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_PickerIndicatorBackground

```
typedef struct {...} ArkUI_PickerIndicatorBackground
```

#### Overview

Defines the style parameter of the background-style indicator of the selected item. The background-style indicator highlights the selected item with a background color and rounded corners, including the background color and corner radius of the selected item.

Usage scenarios:

- Set a custom background style for the selected item in the Picker component, for example, the background of the selected item in the song list in a music player.
- Highlight the currently selected date or time in the date picker to improve user experience.
- Add a rounded-corner background to the selected item in the option list to enhance the visual hierarchy.

**Since**: 23

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [picker.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picker-h)

**Sample**: [native_type_sample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeType/native_type_sample)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t backgroundColor | Background color of the selected item. Default value: **0** (fully transparent, with an ARGB value of 0x00000000, meaning the background is invisible). Format requirement: 0xAARRGGBB format, where the first byte is the alpha channel (**00** indicates fully transparent and **FF** indicates fully opaque), and the second to fourth bytes are the red, green, and blue channels, respectively, for example, **0xFF1122FF**. |
| float topLeftRadius | Radius of the upper left corner. Default value: **0** Unit: vp Value range: Use the smaller of the width and height of the selected item as x. The maximum value does not exceed half of x. If the value is less than 0, the style parameter of the background-style indicator of the selected item fails to be set. If the value is greater than the maximum value, the maximum value is used. |
| float topRightRadius | Radius of the upper right corner. Default value: **0** Unit: vp Value range: Use the smaller of the width and height of the selected item as x. The maximum value does not exceed half of x. If the value is less than 0, the style parameter of the background-style indicator of the selected item fails to be set. If the value is greater than the maximum value, the maximum value is used. |
| float bottomLeftRadius | Radius of the lower left corner. Default value: **0** Unit: vp Value range: Use the smaller of the width and height of the selected item as x. The maximum value does not exceed half of x. If the value is less than 0, the style parameter of the background-style indicator of the selected item fails to be set. If the value is greater than the maximum value, the maximum value is used. |
| float bottomRightRadius | Radius of the lower right corner. Default value: **0** Unit: vp Value range: Use the smaller of the width and height of the selected item as x. The maximum value does not exceed half of x. If the value is less than 0, the style parameter of the background-style indicator of the selected item fails to be set. If the value is greater than the maximum value, the maximum value is used. |
