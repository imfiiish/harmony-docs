---
title: "OH_UsbManager_UsbPipe"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbpipe
fileName: capi-usbmanager-oh-usbmanager-usbpipe
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_UsbManager_UsbPipe

```
typedef struct OH_UsbManager_UsbPipe {...} OH_UsbManager_UsbPipe
```

#### Overview

Defines a USB device pipe used to communicate with an opened device.

**Since:** 26.0.1

**Related module:** [UsbManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager)

**File to include:** [ohusb_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohusb-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t busNum | Bus number of the connected device. **Since Version:** 26.0.1 |
| uint8_t devAddress | Device address of the connected device. **Since Version:** 26.0.1 |
