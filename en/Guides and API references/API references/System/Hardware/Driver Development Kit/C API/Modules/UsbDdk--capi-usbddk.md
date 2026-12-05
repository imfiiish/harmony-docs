---
title: "UsbDdk"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk
fileName: capi-usbddk
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Modules"
updated: "2026-12-02 12:02:27"
---
# UsbDdk

#### Overview

Provides USB DDK APIs to open and close USB interfaces, perform non-isochronous and isochronous data transfer over USB pipes, and implement control transfer and interrupt transfer. This module is applicable to scenarios where underlying interaction and data communication with USB devices are required, helping you efficiently develop USB device drivers.

**System capability**: SystemCapability.Driver.USB.Extension

**Since**: 10

#### Files

| Name | Description |
| --- | --- |
| [usb_ddk_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h) | Declares the USB DDK APIs used by the host to access the device. These APIs provide functions such as USB device management, configuration, and data transmission, helping developers implement underlying interaction and data communication with the USB device. |
| [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h) | Provides the enumeration types and structures used in USB DDK APIs, including core data structures such as USB device description, control transfer, and request pipe, to facilitate driver development. |
