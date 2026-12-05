---
title: "UsbSerial_Params"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-serialddk-usbserial-params
fileName: capi-serialddk-usbserial-params
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbSerial_Params

```
typedef struct UsbSerial_Params {...} __attribute__((aligned(8))) UsbSerial_Params
```

#### Overview

Defines the USB serial port parameters for the USB Serial DDK, which are used for configuring the communication parameters of the USB-to-serial device. The parameter configuration must be consistent with that of the target communication device. Otherwise, the communication may fail. It is commonly used in scenarios where communication with devices through the USB serial port is required, such as industrial control devices, debugging tools, and sensor data collection.

**Since**: 18

**Related module**: [USBSerialDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-serialddk)

**Header file:** [usb_serial_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-serial-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t baudRate | Baud rate, unit: baud. |
| uint8_t nDataBits | Number of data bits. |
| uint8_t nStopBits | Number of stop bits. |
| uint8_t parity | Parity setting (0: no parity; 1: odd parity; 2: even parity). |
