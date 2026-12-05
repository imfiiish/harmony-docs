---
title: "Print_PrinterInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-printerinfo
fileName: capi-oh-print-print-printerinfo
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_PrinterInfo

```
typedef struct {...} Print_PrinterInfo
```

#### Overview

Represents the printer information, including the printer status, capabilities, default attributes, and identification information (such as the printer ID, name, description, location, brand, model, and URI). This API can be used by apps to obtain and display detailed printer information in printing scenarios, helping developers select appropriate printers based on their capabilities and attributes. You can obtain the value by calling [OH_Print_StartPrinterDiscovery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#oh_print_startprinterdiscovery) or [OH_Print_QueryPrinterInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#oh_print_queryprinterinfo).

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Print_PrinterState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_printerstate) printerState | Current running state of the printer. |
| [Print_PrinterCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-printercapability) capability | Capabilities supported by the printer, such as the paper sizes and color modes. |
| [Print_DefaultValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-defaultvalue) defaultValue | Default attributes of the printer, such as the default paper size and color mode. |
| bool isDefaultPrinter | Whether the printer is the default one. The value **true** indicates that the printer is the default one, and the value **false** indicates the opposite. |
| char *printerId | Printer ID. |
| char *printerName | Printer name. |
| char *description | Printer description. |
| char *location | Printer location. |
| char *makeAndModel | Brand and model of the printer. |
| char *printerUri | Printer URI, which is used to locate and access the printer. The value is in the format of **scheme://[user@]host[:port]/resource**. |
| char *detailInfo | Detailed information in JSON format. Supported keys include: - **printerAlias**: string type, indicating the printer alias. **Since:** 24. - **vendorId**: int type, indicating the VID of the USB printer, in the range [0, 65535]. **Since:** 12. - **productId**: int type, indicating the PID of the USB printer, in the range [0, 65535]. **Since:** 12. - **protocol**: string array, indicating the list of protocols supported by the detected printer. The values include ipp, ipps, lpd, and socket. **Since:** 24. - **ipp**: string type, indicating the printer URI corresponding to the detected IPP protocol. **Since:** 24. - **ipps**: string type, indicating the printer URI corresponding to the detected IPPS protocol. **Since:** 24. - **lpd**: string type, indicating the printer URI corresponding to the detected LPD protocol. **Since:** 24. - **socket**: string type, indicating the printer URI corresponding to the detected Socket protocol. **Since:** 24. |
