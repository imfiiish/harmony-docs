---
title: "UsbEndpointDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbendpointdescriptor
fileName: capi-usbddk-usbendpointdescriptor
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbEndpointDescriptor

```
typedef struct UsbEndpointDescriptor {...} __attribute__((packed)) UsbEndpointDescriptor
```

#### Overview

Defines standard endpoint descriptors, which correspond to **Standard Endpoint Descriptor** in the USB protocol.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t bLength | Size of this descriptor, in bytes. |
| uint8_t bDescriptorType | Descriptor type. |
| uint8_t bEndpointAddress | Endpoint address, including the endpoint number and endpoint direction. |
| uint8_t bmAttributes | Endpoint attributes, including the transfer type, synchronization type, and usage type. |
| uint16_t wMaxPacketSize | Maximum packet size supported by an endpoint, in bytes. |
| uint8_t bInterval | Interval for polling endpoints for data transfer. |
| uint8_t bRefresh | Refresh rate for audio devices. |
| uint8_t bSynchAddress | Endpoint synchronization address for audio devices. |
