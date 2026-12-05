---
title: "UsbConfigDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbconfigdescriptor
fileName: capi-usbddk-usbconfigdescriptor
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbConfigDescriptor

```
typedef struct UsbConfigDescriptor {...} __attribute__((packed)) UsbConfigDescriptor
```

#### Overview

Defines standard configuration descriptors, which correspond to **Standard Configuration Descriptor** in the USB protocol.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t bLength | Size of this descriptor, in bytes. |
| uint8_t bDescriptorType | Descriptor type. |
| uint16_t wTotalLength | Total length of the configuration descriptor, including the configuration, interface, endpoint, and class- or vendor-specific descriptors, in bytes. |
| uint8_t bNumInterfaces | Number of interfaces supported by the configuration. |
| uint8_t bConfigurationValue | Value used to set the configuration and select the current configuration. |
| uint8_t iConfiguration | Index of the string descriptor that describes the configuration. |
| uint8_t bmAttributes | Configuration attributes, including the power supply mode and remote wakeup. |
| uint8_t bMaxPower | Maximum power consumption of the bus-powered USB device, in 2 mA. |
