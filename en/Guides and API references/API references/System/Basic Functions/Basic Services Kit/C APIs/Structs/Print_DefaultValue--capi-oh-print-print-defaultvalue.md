---
title: "Print_DefaultValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-defaultvalue
fileName: capi-oh-print-print-defaultvalue
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_DefaultValue

```
typedef struct {...} Print_DefaultValue
```

#### Overview

Enumerates default attributes of a printer, including the color mode, duplex mode, media type, paper size, margin, paper source, print quality, copies, resolution, and orientation.

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Print_ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_colormode) defaultColorMode | Default color mode, which indicates the color mode of the print output. The value is determined by the color modes supported by the printer. |
| [Print_DuplexMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_duplexmode) defaultDuplexMode | Default duplex mode, which indicates whether printing is single-sided or double-sided. The value is determined by the duplex modes supported by the printer. |
| char *defaultMediaType | Default media type, which indicates the type of media (such as ordinary paper or glossy paper) used for printing. The value is determined by the media types supported by the printer. |
| char *defaultPageSizeId | Default page size ID, such as **A4** or **Letter**. It is used for printing. The value is determined by the page sizes supported by the printer. |
| [Print_Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-margin) defaultMargin | Default margin, which indicates the margin settings of the printed page. The value is determined by the margins supported by the printer. |
| char *defaultPaperSource | Default paper source, which indicates the paper source (such as automatic paper feeder or manual feeding) used for printing. The value is determined by the paper sources supported by the printer. |
| [Print_Quality](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_quality) defaultPrintQuality | Default print quality, which indicates the quality level of the print. The value is determined by the print quality supported by the printer. |
| uint32_t defaultCopies | Default number of copies. The value must be greater than or equal to 1. |
| [Print_Resolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-resolution) defaultResolution | Default resolution, which indicates the resolution of the print. The value is determined by the resolutions supported by the printer. |
| [Print_OrientationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_orientationmode) defaultOrientation | Default print orientation, which indicates the orientation (such as portrait or landscape) of the print. The value is determined by the print orientations supported by the printer. |
| char *otherDefaultValues | Other default values in JSON format, which indicate additional default print attributes that are not listed in the preceding member variables. The key-value pairs that can be set are determined by the extended capabilities supported by the printer. |
