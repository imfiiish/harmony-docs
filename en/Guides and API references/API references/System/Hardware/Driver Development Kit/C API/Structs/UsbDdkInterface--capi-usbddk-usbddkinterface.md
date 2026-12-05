---
title: "UsbDdkInterface"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkinterface
fileName: capi-usbddk-usbddkinterface
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbDdkInterface

```
typedef struct UsbDdkInterface {...} UsbDdkInterface
```

#### Overview

Defines a USB DDK API, which is a collection of alternate settings for a particular USB interface.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t numAltsetting | Number of alternate settings of the USB interface. |
| [struct UsbDdkInterfaceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkinterfacedescriptor)* altsetting | Pointer to the array of alternate settings of the USB interface. The length of the array is specified by **numAltsetting**. |
