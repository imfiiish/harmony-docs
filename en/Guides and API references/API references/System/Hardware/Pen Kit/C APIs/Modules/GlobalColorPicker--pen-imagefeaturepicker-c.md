---
title: "GlobalColorPicker"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c
fileName: pen-imagefeaturepicker-c
lang: en
section: "Guides and API references > API references > System > Hardware > Pen Kit > C APIs > Modules"
updated: "2026-12-02 12:02:17"
---
# GlobalColorPicker

#### Overview

This module provides the global color picker capability.

**System capability:** SystemCapability.Stylus.ColorPicker

**Since:** 5.0.0(12)

#### Summary

#### Files

| Name | Description |
| --- | --- |
| [native_gcp_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-headerfile-declare) | Declares the global color picker capability. |

#### Structs

| Name | Description |
| --- | --- |
| struct [HMS_GCP_Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-struct-color) | Defines the struct of a color value. |
| struct [HMS_GCP_PickedColorInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-struct-colorinfo) | Defines the struct of picked color information. |

#### Types

| Name | Description |
| --- | --- |
| typedef void(* [HMS_GCP_OnResult](#hms_gcp_onresult)) (void *userData, [HMS_GCP_PickedColorInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-struct-colorinfo) colorInfo, const int32_t code) | Callback used to receive the picked color result. |

#### Enums

| Name | Description |
| --- | --- |
| [HMS_GCP_ColorSpace](#hms_gcp_colorspace) { HMS_GCP_UNKNOWN = 0, HMS_GCP_ADOBE_RGB_1998 = 1, HMS_GCP_DCI_P3 = 2, HMS_GCP_DISPLAY_P3 = 3, HMS_GCP_SRGB = 4, HMS_GCP_BT709 = 6, HMS_GCP_BT601_EBU = 7, HMS_GCP_BT601_SMPTE_C = 8, HMS_GCP_BT2020_HLG = 9, HMS_GCP_BT2020_PQ = 10, HMS_GCP_P3_HLG = 11, HMS_GCP_P3_PQ = 12, HMS_GCP_ADOBE_RGB_1998_LIMIT = 13, HMS_GCP_DISPLAY_P3_LIMIT = 14, HMS_GCP_SRGB_LIMIT = 15, HMS_GCP_BT709_LIMIT = 16, HMS_GCP_BT601_EBU_LIMIT = 17, HMS_GCP_BT601_SMPTE_C_LIMIT = 18, HMS_GCP_BT2020_HLG_LIMIT = 19, HMS_GCP_BT2020_PQ_LIMIT = 20, HMS_GCP_P3_HLG_LIMIT = 21, HMS_GCP_P3_PQ_LIMIT = 22, HMS_GCP_LINEAR_P3 = 23, HMS_GCP_LINEAR_SRGB = 24, HMS_GCP_LINEAR_BT2020 = 25, CUSTOM = 5 } | Enumeration of color space. |

#### Functions

| Name | Description |
| --- | --- |
| int32_t [HMS_GCP_StartColorPicker](#hms_gcp_startcolorpicker) (int32_t initialPosX, int32_t initialPosY, [HMS_GCP_OnResult](#hms_gcp_onresult) onResultCallback, void *userData) | Starts the global color picker. This API is used to start the color picker. The color value is not displayed when the color picker is moved. |
| int32_t [HMS_GCP_StartColorPickerWithColorValue](#hms_gcp_startcolorpickerwithcolorvalue) (int32_t initialPosX, int32_t initialPosY, [HMS_GCP_OnResult](#hms_gcp_onresult) onResultCallback, void *userData) | Starts the global color picker. This API is used to start the color picker. The color value is displayed when the color picker is moved. **Since:** 5.1.0(18) |

#### Type Description

#### HMS_GCP_OnResult

```
typedef void(* HMS_GCP_OnResult) (void *userData, HMS_GCP_PickedColorInfo colorInfo, const int32_t code)
```

**Description**

Callback used to receive the picked color result.

**Since:** 5.0.0(12)

| Name | Description |
| --- | --- |
| userData | Pointer to user data. It can be a null pointer. |
| colorInfo | Picked color information that needs to be saved by the user. |
| code | Result code. **0**: Color successfully picked. **1013900001**: IPC failed. **1013900002**: Insufficient memory. **1013900003**: Invalid service. **1013900004**: Multi-app calling. **1013900005**: Background service call. |

#### Enumeration Type Description

#### HMS_GCP_ColorSpace

```
enum HMS_GCP_ColorSpace
```

**Description**

Enumeration of color space.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| HMS_GCP_UNKNOWN | Unknown color space. |
| HMS_GCP_ADOBE_RGB_1998 | Color space based on Adobe RGB. |
| HMS_GCP_DCI_P3 | Color space based on SMPTE RP 431-2-2007 and IEC 61966-2.1:1999. |
| HMS_GCP_DISPLAY_P3 | Color space based on SMPTE RP 431-2-2007 and IEC 61966-2.1:1999. |
| HMS_GCP_SRGB | Color space based on the standard red, green, and blue (sRGB) of IEC 61966-2.1:1999. |
| HMS_GCP_BT709 | Color space based on ITU-R BT.709 and PRIMARIES_BT709 \| TRANSFUNC_BT709 \| RANGE_FULL. |
| HMS_GCP_BT601_EBU | Color space based on ITU-R BT.601 and PRIMARIES_BT601_P \| TRANSFUNC_BT709 \| RANGE_FULL. |
| HMS_GCP_BT601_SMPTE_C | Color space based on ITU-R BT.601 and PRIMARIES_BT601_N \| TRANSFUNC_BT709 \| RANGE_FULL. |
| HMS_GCP_BT2020_HLG | Color space based on ITU-R BT.2020 and PRIMARIES_BT2020 \| TRANSFUNC_HLG \| RANGE_FULL. |
| HMS_GCP_BT2020_PQ | Color space based on ITU-R BT.2020 and PRIMARIES_BT2020 \| TRANSFUNC_PQ \| RANGE_FULL. |
| HMS_GCP_P3_HLG | PRIMARIES_P3_D65 \| TRANSFUNC_HLG \| RANGE_FULL. |
| HMS_GCP_P3_PQ | PRIMARIES_P3_D65 \| TRANSFUNC_PQ \| RANGE_FULL. |
| HMS_GCP_ADOBE_RGB_1998_LIMIT | PRIMARIES_ADOBE_RGB \| TRANSFUNC_ADOBE_RGB \| RANGE_LIMIT. |
| HMS_GCP_DISPLAY_P3_LIMIT | PRIMARIES_P3_D65 \| TRANSFUNC_SRGB \| RANGE_LIMIT. |
| HMS_GCP_SRGB_LIMIT | PRIMARIES_SRGB \| TRANSFUNC_SRGB \| RANGE_LIMIT. |
| HMS_GCP_BT709_LIMIT | PRIMARIES_BT709 \| TRANSFUNC_BT709 \| RANGE_LIMIT. |
| HMS_GCP_BT601_EBU_LIMIT | PRIMARIES_BT601_P \| TRANSFUNC_BT709 \| RANGE_LIMIT. |
| HMS_GCP_BT601_SMPTE_C_LIMIT | PRIMARIES_BT601_N \| TRANSFUNC_BT709 \| RANGE_LIMIT. |
| HMS_GCP_BT2020_HLG_LIMIT | PRIMARIES_BT2020 \| TRANSFUNC_HLG \| RANGE_LIMIT. |
| HMS_GCP_BT2020_PQ_LIMIT | PRIMARIES_BT2020 \| TRANSFUNC_PQ \| RANGE_LIMIT. |
| HMS_GCP_P3_HLG_LIMIT | PRIMARIES_P3_D65 \| TRANSFUNC_HLG \| RANGE_LIMIT. |
| HMS_GCP_P3_PQ_LIMIT | PRIMARIES_P3_D65 \| TRANSFUNC_PQ \| RANGE_LIMIT. |
| HMS_GCP_LINEAR_P3 | PRIMARIES_P3_D65 \| TRANSFUNC_LINEAR. |
| HMS_GCP_LINEAR_SRGB | PRIMARIES_SRGB \| TRANSFUNC_LINEAR. |
| HMS_GCP_LINEAR_BT2020 | PRIMARIES_BT2020 \| TRANSFUNC_LINEAR. |
| CUSTOM | Custom color space. |

#### Function Description

#### HMS_GCP_StartColorPicker()

```
int32_t HMS_GCP_StartColorPicker (int32_t initialPosX, int32_t initialPosY, HMS_GCP_OnResult onResultCallback, void *userData)
```

**Description**

Starts the global color picker. The color value is not displayed when the color picker is moved.

**Since:** 5.0.0(12)

| Name | Description |
| --- | --- |
| initialPosX | X coordinate of the initial position of the color picker. The value ranges from 0 to the actual screen width, in pixels. |
| initialPosY | Y coordinate of the initial position of the color picker. The value ranges from 0 to the actual screen height, in pixels. |
| onResultCallback | Callback for receiving the picked color information. |
| userData | Pointer to user data. It can be a null pointer. |

#### HMS_GCP_StartColorPickerWithColorValue()

```
int32_t HMS_GCP_StartColorPickerWithColorValue (int32_t initialPosX, int32_t initialPosY, HMS_GCP_OnResult onResultCallback, void *userData)
```

**Description**

Starts the global color picker.

This API is used to start the color picker. The color value is displayed when the color picker is moved.

**Since:** 5.1.0(18)

| Name | Description |
| --- | --- |
| initialPosX | X coordinate of the initial position of the color picker. The value ranges from 0 to the actual screen width, in pixels. |
| initialPosY | Y coordinate of the initial position of the color picker. The value ranges from 0 to the actual screen height, in pixels. |
| onResultCallback | Callback for receiving the picked color information. |
| userData | Pointer to user data. It can be a null pointer. |

**Returns:** result code.

**0**: Color successfully picked.

**1013900001**: IPC failed.

**1013900002**: Insufficient memory.

**1013900003**: Invalid service.

**1013900004**: Multi-app calling.

**1013900005**: Background service call.
