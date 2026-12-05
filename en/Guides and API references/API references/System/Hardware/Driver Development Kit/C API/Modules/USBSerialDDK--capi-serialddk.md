---
title: "USBSerialDDK"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-serialddk
fileName: capi-serialddk
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Modules"
updated: "2026-12-02 12:02:28"
---
# USBSerialDDK

#### Overview

Provides USB Serial Driver Development Kit (USB Serial DDK) APIs, including the enum types and data structs used by USB Serial DDK APIs. Serial port communication is often used in industrial scenarios and some legacy devices, such as card issuers and ID card readers. By using the USB Serial DDK, you can develop USB serial port peripherals extension drivers.

**System capability**: SystemCapability.Driver.UsbSerial.Extension

**Since**: 18

#### Files

| Name | Description |
| --- | --- |
| [usb_serial_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-serial-api-h) | Declares the USB Serial DDK APIs used by the host to access the serial port device. It provides the capabilities of reading data from and writing data to serial ports and configuring parameters. This API is applicable to scenarios where serial port devices need to be accessed through the USB port, such as industrial control and embedded device communication. |
| [usb_serial_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-serial-types-h) | Provides the enumeration types and structures used in USB Serial DDK APIs. It is used for USB serial port driver development, simplifying operations such as parameter configuration, return code processing, and flow control for serial port devices, and improving driver development efficiency. |
