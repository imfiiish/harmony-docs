---
title: "UsbDdkConfigDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkconfigdescriptor
fileName: capi-usbddk-usbddkconfigdescriptor
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbDdkConfigDescriptor

```
typedef struct UsbDdkConfigDescriptor {...} UsbDdkConfigDescriptor
```

#### Overview

Configuration descriptor, which contains information such as the standard configuration descriptor and interface descriptor.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [struct UsbConfigDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbconfigdescriptor) configDescriptor | Standard configuration descriptor. |
| [struct UsbDdkInterface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkinterface)* interface | Interfaces contained in the configuration. |
| const uint8_t* extra | Pointer to the unparsed descriptor, which contains class-specific or vendor-specific descriptors. |
| uint32_t extraLength | Length of the unresolved descriptor. |
