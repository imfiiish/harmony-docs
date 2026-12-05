---
title: "HMS_GCP_PickedColorInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-struct-colorinfo
fileName: pen-imagefeaturepicker-struct-colorinfo
lang: en
section: "Guides and API references > API references > System > Hardware > Pen Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# HMS_GCP_PickedColorInfo

#### Overview

Defines the struct of picked color information.

**System capability:** SystemCapability.Stylus.ColorPicker

**Since:** 5.0.0(12)

**Related module:** [GlobalColorPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c)

**Header file:** [native_gcp_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-headerfile-declare)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [HMS_GCP_Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-struct-color) color | Picked color value. |
| [HMS_GCP_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c#hms_gcp_colorspace) colorSpace | Color space to which the color belongs. |
| int64_t [timestamp](#timestamp) | Timestamp when the color is picked, in milliseconds. |

#### Struct Member Variable Description

#### color

```
HMS_GCP_Color HMS_GCP_PickedColorInfo::color
```

**Description**

Picked color value.

#### colorSpace

```
HMS_GCP_ColorSpace HMS_GCP_PickedColorInfo::colorSpace
```

**Description**

Color space to which the color belongs.

#### timestamp

```
int64_t HMS_GCP_PickedColorInfo::timestamp
```

**Description**

Timestamp when the color is picked, in milliseconds.
