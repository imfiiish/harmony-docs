---
title: "UsbDdkInterfaceDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkinterfacedescriptor
fileName: capi-usbddk-usbddkinterfacedescriptor
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbDdkInterfaceDescriptor

```
typedef struct UsbDdkInterfaceDescriptor {...} UsbDdkInterfaceDescriptor
```

#### Overview

Interface descriptor, which contains information such as the standard interface descriptor and endpoint descriptors.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [struct UsbInterfaceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbinterfacedescriptor) interfaceDescriptor | Standard USB interface descriptor. |
| [struct UsbDdkEndpointDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkendpointdescriptor)* endPoint | Pointer to the endpoint descriptor contained in this interface. A null pointer indicates that there is no endpoint (excluding control endpoint 0). |
| const uint8_t* extra | Pointer to the unparsed descriptor, which contains class-specific or vendor-specific descriptors. |
| uint32_t extraLength | Length of the unresolved descriptor. |
