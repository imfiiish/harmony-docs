---
title: "Scan_PictureScanProgress"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan-scan-picturescanprogress
fileName: capi-oh-scan-scan-picturescanprogress
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Scan_PictureScanProgress

```
typedef struct {...} Scan_PictureScanProgress
```

#### Overview

Defines the progress of scanning a picture by the scanner. This struct contains the **progress**, **fd** (file descriptor), and **isFinal** (whether the picture is the last one to be scanned) attributes. It can be used to track the picture scanning status in real time and obtain the scanning result file in an app. For details about the implementation mechanism, see [OH_Scan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan).

**Since**: 12

**Related module**: [OH_Scan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan)

**Header file**: [ohscan.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohscan-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t progress | Picture scanning progress, in percentage. The value range is [0, 100]. The value **0** indicates that the scanning starts, and the value **100** indicates that the scanning is complete. |
| int32_t fd | File descriptor of the scanned picture, which is used to read the image data transmitted by the scanner. **fd** is valid only when the value of **progress** is **100**. |
| bool isFinal | Whether the picture is the last one to be scanned. The value **true** indicates that the picture is the last one to be scanned, and **false** indicates that the picture is not the last one. **isFinal** is valid only when the value of **progress** is **100**. |
