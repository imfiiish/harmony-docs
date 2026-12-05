---
title: "OH_UsbManager_UsbDevice"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbdevice
fileName: capi-usbmanager-oh-usbmanager-usbdevice
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_UsbManager_UsbDevice

```
typedef struct OH_UsbManager_UsbDevice {...} OH_UsbManager_UsbDevice
```

#### Overview

Defines a flattened representation of a USB device.

**Since:** 26.0.1

**Related module:** [UsbManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager)

**File to include:** [ohusb_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohusb-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t busNum | Bus number of the USB device. **Since:** 26.0.1 |
| uint8_t devAddress | Address of the device on the bus. **Since:** 26.0.1 |
| const char *name | Device name, in the format of < bus number >-< device address >. **Since:** 26.0.1 |
| const char *manufacturerName | Manufacturer name. **Since:** 26.0.1 |
| const char *productName | Product name. **Since:** 26.0.1 |
| const char *version | Device version. **Since:** 26.0.1 |
| uint16_t vendorId | Vendor ID. **Since:** 26.0.1 |
| uint16_t productId | Product ID. **Since:** 26.0.1 |
| uint8_t clazz | Device class. **Since:** 26.0.1 |
| uint8_t subClass | Device subclass. **Since:** 26.0.1 |
| uint8_t protocol | Device protocol. **Since:** 26.0.1 |
| [OH_UsbManager_UsbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbconfig) *configs | Pointer to the device configuration descriptor information. **Since:** 26.0.1 |
| uint32_t configCount | Number of configurations in the device. **Since:** 26.0.1 |
