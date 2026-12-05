---
title: "Scan_ScannerDevice"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan-scan-scannerdevice
fileName: capi-oh-scan-scan-scannerdevice
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Scan_ScannerDevice

```
typedef struct {...} Scan_ScannerDevice
```

#### Overview

Represents the scanner device information, including the scanner ID, manufacturer, model, discovery mode, and serial number. It is used to obtain device details during the scanner discovery process. You can obtain this struct using the scanner discovery API to select the target scanner for scanning. For details about the design logic of the related module, see [OH_Scan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan).

**Since**: 12

**Related module**: [OH_Scan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-scan)

**Header file**: [ohscan.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohscan-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* scannerId | Scanner ID. |
| const char* manufacturer | Scanner manufacturer. |
| const char* model | Scanner model. |
| const char* discoverMode | Scanner discovery mode, indicating how the scanner is discovered by the system. The value **TCP** indicates that the scanner is discovered over the network, and the value **USB** indicates that the scanner is discovered through the USB connection. |
| const char* serialNumber | Scanner serial number. |
