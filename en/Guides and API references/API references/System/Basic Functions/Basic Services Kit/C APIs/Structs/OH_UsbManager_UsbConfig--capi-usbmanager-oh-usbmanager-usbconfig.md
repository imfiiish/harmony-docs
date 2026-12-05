---
title: "OH_UsbManager_UsbConfig"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbconfig
fileName: capi-usbmanager-oh-usbmanager-usbconfig
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_UsbManager_UsbConfig

```
typedef struct OH_UsbManager_UsbConfig {...} OH_UsbManager_UsbConfig
```

#### Overview

Defines a USB configuration. An [OH_UsbManager_UsbDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbdevice) can contain multiple

**OH_UsbManager_UsbConfig** instances.

**Since:** 26.0.1

**Related module:** [UsbManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager)

**File to include:** [ohusb_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohusb-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t id | Unique ID of the USB configuration. **Since:** 26.0.1 |
| uint8_t attributes | Configuration attributes. **Since:** 26.0.1 |
| uint8_t maxPower | Maximum power consumption, in mA. **Since:** 26.0.1 |
| const char *name | Configuration name, which can be empty. **Since:** 26.0.1 |
| bool isRemoteWakeup | Whether remote wakeup is supported. The value true means remote wakeup is supported, and false means the opposite. **Since:** 26.0.1 |
| bool isSelfPowered | Whether self-powered is supported. The value true means self-powered is supported, and false means the opposite. **Since:** 26.0.1 |
| [OH_UsbManager_UsbInterface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbinterface) *interfaces | Supported interface attributes. **Since:** 26.0.1 |
| uint32_t interfaceCount | Number of interfaces in the configuration. **Since:** 26.0.1 |
