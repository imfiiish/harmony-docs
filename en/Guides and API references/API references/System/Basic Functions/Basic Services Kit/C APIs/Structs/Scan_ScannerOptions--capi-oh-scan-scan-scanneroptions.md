---
title: "Scan_ScannerOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan-scan-scanneroptions
fileName: capi-oh-scan-scan-scanneroptions
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Scan_ScannerOptions

```
typedef struct {...} Scan_ScannerOptions
```

#### Overview

Represents the configurable parameter options of a scanner, used to configure scanner parameters, including the option titles, descriptions, configurable ranges, and the number of options. Each option consists of a set of titles, descriptions, and configurable ranges, which are stored as parallel arrays. optionCount indicates the total number of options. A developer can access titles[i], descriptions[i], and ranges[i] simultaneously by using the index i (where 0 ≤ i < optionCount) to obtain the complete information of the i-th option. Ensure that the lengths of the titles, descriptions, and ranges arrays are consistent and equal to optionCount; otherwise, the complete information of an option may not be obtained correctly.

**Since**: 12

**Related module**: [OH_Scan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan)

**Header file**: [ohscan.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohscan-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char** titles | Option titles. |
| char** descriptions | Option descriptions. |
| char** ranges | Ranges of options. |
| int32_t optionCount | Number of options. |
