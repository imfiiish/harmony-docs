---
title: "UsbDeviceMemMap"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbdevicememmap
fileName: capi-usbddk-usbdevicememmap
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbDeviceMemMap

```
typedef struct UsbDeviceMemMap {...} UsbDeviceMemMap
```

#### Overview

Defines the device memory map created by calling [OH_Usb_CreateDeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_createdevicememmap). A buffer using the device memory map can provide better data transfer performance.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t* const address | Buffer address. |
| const size_t size | Buffer size, in bytes. The value must be greater than 0. |
| uint32_t offset | Offset of the used buffer. The default value is **0**, indicating that there is no offset. The offset is calculated from the buffer address. The sum of **offset** and **bufferLength** must be less than or equal to **size**. |
| uint32_t bufferLength | Length of the used buffer. By default, the value is equal to the buffer size, indicating that the entire buffer is used. The sum of **offset** and **bufferLength** must be less than or equal to **size**. |
| uint32_t transferedLength | Length of the data actually transferred, in bytes. |
