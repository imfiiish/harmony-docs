---
title: "UsbInterfaceDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbinterfacedescriptor
fileName: capi-usbddk-usbinterfacedescriptor
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbInterfaceDescriptor

```
typedef struct UsbInterfaceDescriptor {...} __attribute__((packed)) UsbInterfaceDescriptor
```

#### Overview

Defines standard interface descriptors, which correspond to **Standard Interface Descriptor** in the USB protocol.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t bLength | Size of this descriptor, in bytes. |
| uint8_t bDescriptorType | Descriptor type. |
| uint8_t bInterfaceNumber | Interface ID. |
| uint8_t bAlternateSetting | Value used to select the alternate setting of the interface. |
| uint8_t bNumEndpoints | Number of endpoints (excluding endpoint 0) used by the interface. |
| uint8_t bInterfaceClass | Interface class code allocated by the USB-IF. |
| uint8_t bInterfaceSubClass | Interface subclass code allocated by the USB-IF. The value is limited by that of **bInterfaceClass**. |
| uint8_t bInterfaceProtocol | Interface protocol code allocated by the USB-IF. The value is limited by that of **bInterfaceClass** and **bInterfaceSubClass**. |
| uint8_t iInterface | Index of the string descriptor that describes the interface. |
