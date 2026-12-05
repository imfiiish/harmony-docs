---
title: "UsbRequestPipe"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbrequestpipe
fileName: capi-usbddk-usbrequestpipe
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# UsbRequestPipe

```
typedef struct UsbRequestPipe {...} __attribute__((aligned(8))) UsbRequestPipe
```

#### Overview

Defines a request pipe, which is actually a USB data transfer request. It describes the basic configuration parameters for USB data transfer, including the interface handle, endpoint address, and timeout interval. This API applies to scenarios where USB data transfer is required.

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

**Header file:** [usb_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t interfaceHandle | Interface handle, which identifies an interface on the USB device. The handle is obtained by calling [OH_Usb_ClaimInterface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_claiminterface). |
| uint32_t timeout | Timeout interval, in milliseconds. The value **0** indicates that the operation is performed until it is complete. A non-zero value indicates that the operation times out if it is not complete within the specified milliseconds. |
| uint8_t endpoint | Endpoint address. |
