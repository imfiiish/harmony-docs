---
title: "HMS_GCP_Color"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-struct-color
fileName: pen-imagefeaturepicker-struct-color
lang: en
section: "Guides and API references > API references > System > Hardware > Pen Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:42"
---
# HMS_GCP_Color

#### Overview

Defines the struct of a color value, which is used to display the color value extracted by the global color picker.

**System capability:** SystemCapability.Stylus.ColorPicker

**Since:** 5.0.0(12)

**Related module:** [GlobalColorPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-imagefeaturepicker-c)

**Header file:** [native_gcp_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-headerfile-declare)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t [red](#red) | Red color gamut. |
| int32_t [green](#green) | Green color gamut. |
| int32_t [blue](#blue) | Blue color gamut. |
| int32_t [alpha](#alpha) | Opacity. |

#### Struct Member Variable Description

#### alpha

```
int32_t HMS_GCP_Color::alpha
```

**Description**

Opacity.

#### blue

```
int32_t HMS_GCP_Color::blue
```

**Description**

Blue color gamut.

#### green

```
int32_t HMS_GCP_Color::green
```

**Description**

Green color gamut.

#### red

```
int32_t HMS_GCP_Color::red
```

**Description**

Red color gamut.
