---
title: "OH_UsbManager_UsbEndpoint"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbendpoint
fileName: capi-usbmanager-oh-usbmanager-usbendpoint
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_UsbManager_UsbEndpoint

```
typedef struct OH_UsbManager_UsbEndpoint {...} OH_UsbManager_UsbEndpoint
```

#### Overview

Defines a USB endpoint used to send or receive data. The endpoint is obtained from [OH_UsbManager_UsbInterface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbinterface).

**Since:** 26.0.1

**Related module:** [UsbManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbmanager)

**File to include:** [ohusb_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohusb-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t address | Endpoint address. **Since:** 26.0.1 |
| uint8_t attributes | Endpoint attributes. **Since:** 26.0.1 |
| uint8_t interval | Data transfer interval of the endpoint. For an interrupt endpoint, the unit is millisecond. For an isochronous endpoint, the unit depends on the device speed. **Since:** 26.0.1 |
| uint16_t maxPacketSize | Maximum size of a data packet on the endpoint, in bytes. **Since:** 26.0.1 |
| [OH_UsbManager_RequestDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohusb-manager-h#oh_usbmanager_requestdirection) direction | Endpoint direction. **Since:** 26.0.1 |
| uint8_t number | Endpoint number. **Since:** 26.0.1 |
| uint8_t type | Endpoint type. **Since:** 26.0.1 |
| uint8_t interfaceId | Unique identifier of the interface to which the endpoint belongs. **Since:** 26.0.1 |
