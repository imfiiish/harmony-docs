---
title: "UsbDdkEndpointDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkendpointdescriptor
fileName: capi-usbddk-usbddkendpointdescriptor
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbDdkEndpointDescriptor

```
typedef struct UsbDdkEndpointDescriptor {...} UsbDdkEndpointDescriptor
```

#### Overview

Describes an endpoint descriptor, including the standard endpoint descriptor and unparsed descriptor information.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [struct UsbEndpointDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbendpointdescriptor) endpointDescriptor | Standard endpoint descriptor. |
| const uint8_t* extra | Pointer to the unparsed descriptor, containing class-specific or vendor-specific descriptors. |
| uint32_t extraLength | Length of the unresolved descriptor. |
