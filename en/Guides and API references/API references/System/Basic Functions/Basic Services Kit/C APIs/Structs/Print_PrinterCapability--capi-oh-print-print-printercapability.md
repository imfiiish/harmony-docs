---
title: "Print_PrinterCapability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-printercapability
fileName: capi-oh-print-print-printercapability
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_PrinterCapability

```
typedef struct {...} Print_PrinterCapability
```

#### Overview

Describes the printer capabilities, including the supported colors, duplex modes, paper sizes, media types, print quality, paper sources, copies, resolution, print orientations, and advanced capabilities. This API can be used to query or match printer capabilities, helping developers configure and adapt print tasks based on printer capabilities.

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Print_ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_colormode) *supportedColorModes | Array of supported color modes. The array length is determined by **supportedColorModesCount**. |
| uint32_t supportedColorModesCount | Number of supported color modes, which is the same as the actual number of elements in the **supportedColorModes** array. |
| [Print_DuplexMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_duplexmode) *supportedDuplexModes | Array of supported duplex modes. The array length is determined by **supportedDuplexModesCount**. |
| uint32_t supportedDuplexModesCount | Number of supported duplex modes, which is the same as the actual number of elements in the **supportedDuplexModes** array. |
| [Print_PageSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-pagesize) *supportedPageSizes | Array of supported paper sizes. The array length is determined by **supportedPageSizesCount**. |
| uint32_t supportedPageSizesCount | Number of supported paper sizes, which is the same as the actual number of elements in the **supportedPageSizes** array. |
| char *supportedMediaTypes | Supported print media types. The value is a string in JSON format and determined by the printer. |
| [Print_Quality](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_quality) *supportedQualities | Array of supported print quality options. The array length is determined by **supportedQualitiesCount**. |
| uint32_t supportedQualitiesCount | Number of supported print quality options, which is the same as the actual number of elements in the **supportedQualities** array. |
| char *supportedPaperSources | Supported paper sources. The value is a string in JSON array format and determined by the printer. |
| uint32_t supportedCopies | Number of supported copies. The value is determined by the printer capability. |
| [Print_Resolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-resolution) *supportedResolutions | Array of supported printer resolutions. The array length is determined by **supportedResolutionsCount**. |
| uint32_t supportedResolutionsCount | Number of supported printer resolutions, which is the same as the actual number of elements in the **supportedResolutions** array. |
| [Print_OrientationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_orientationmode) *supportedOrientations | Array of supported print orientation modes. The array length is determined by **supportedOrientationsCount**. |
| uint32_t supportedOrientationsCount | Number of supported print orientation modes, which is the same as the actual number of elements in the **supportedOrientations** array. |
| char *advancedCapability | Advanced capability. The value is a string in JSON format. This parameter is used to describe printer features other than those described above. The specific field names and values of the JSON object are determined by the printer. You need to parse the JSON object based on the actual returned content. |
