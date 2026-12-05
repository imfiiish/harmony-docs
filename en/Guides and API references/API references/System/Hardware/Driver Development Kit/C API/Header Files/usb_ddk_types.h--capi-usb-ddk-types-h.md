---
title: "usb_ddk_types.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-types-h
fileName: capi-usb-ddk-types-h
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Header Files"
updated: "2026-12-02 12:02:38"
---
# usb_ddk_types.h

#### Overview

Provides the enumeration types and structures used in USB DDK APIs, including core data structures such as USB device description, control transfer, and request pipe, to facilitate driver development.

**File to include**: <usb/usb_ddk_types.h>

**Library**: libusb_ndk.z.so

**System capability**: SystemCapability.Driver.USB.Extension

**Since**: 10

**Related module**: [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [UsbControlRequestSetup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbcontrolrequestsetup) | UsbControlRequestSetup | Setup data for control transfer. It corresponds to **Setup Data** in the USB protocol. |
| [UsbDeviceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbdevicedescriptor) | UsbDeviceDescriptor | Standard device descriptor, which corresponds to **Standard Device Descriptor** in the USB protocol. |
| [UsbConfigDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbconfigdescriptor) | UsbConfigDescriptor | Standard configuration descriptor, which corresponds to **Standard Configuration Descriptor** in the USB protocol. |
| [UsbInterfaceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbinterfacedescriptor) | UsbInterfaceDescriptor | Standard interface descriptor, which corresponds to **Standard Interface Descriptor** in the USB protocol. |
| [UsbEndpointDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbendpointdescriptor) | UsbEndpointDescriptor | Standard endpoint descriptor, which corresponds to **Standard Endpoint Descriptor** in the USB protocol. |
| [UsbDdkEndpointDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkendpointdescriptor) | UsbDdkEndpointDescriptor | Describes the endpoint descriptor, including the standard endpoint descriptor and unparsed descriptor information. |
| [UsbDdkInterfaceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkinterfacedescriptor) | UsbDdkInterfaceDescriptor | Describes the interface descriptor, including the standard interface descriptor and endpoint descriptors. |
| [UsbDdkInterface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkinterface) | UsbDdkInterface | USB DDK API, which is a collection of alternate settings for a particular USB interface. |
| [UsbDdkConfigDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbddkconfigdescriptor) | UsbDdkConfigDescriptor | Describes the configuration descriptor, including the standard configuration descriptor and interface descriptors. |
| [UsbRequestPipe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbrequestpipe) | UsbRequestPipe | Defines a request pipe, which is actually a USB data transfer request. It describes the basic configuration parameters for USB data transfer, including the interface handle, endpoint address, and timeout interval. This API applies to scenarios where USB data transfer is required. |
| [UsbDeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usbdevicememmap) | UsbDeviceMemMap | Defines the device memory map created by calling [OH_Usb_CreateDeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_createdevicememmap). A buffer using the device memory map can provide better data transfer performance. |
| [Usb_DeviceArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usb-devicearray) | Usb_DeviceArray | Defines the device ID array, which is used to store the device IDs and device quantity obtained using [OH_Usb_GetDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_getdevices). After using the structure, you must release the memory allocated for the device ID array. Otherwise, resource leaks may occur. |
| [Usb_NonRootHubArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk-usb-nonroothubarray) | Usb_NonRootHubArray | Defines the non-root hub array, which is used to store the non-root hub IDs and quantity obtained using [OH_Usb_GetNonRootHubs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_getnonroothubs). After using the structure, you must release the memory allocated for the non-root hub ID array. Otherwise, resource leaks may occur. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [UsbDdkErrCode](#usbddkerrcode) | UsbDdkErrCode | Enumerates the USB DDK error code definitions. |

#### Enum Description

#### UsbDdkErrCode

```
enum UsbDdkErrCode
```

**Description**

Enumerates the USB DDK error code definitions.

**Since**: 10

| Enum | Description |
| --- | --- |
| USB_DDK_SUCCESS = 0 | Operation succeeded. |
| USB_DDK_FAILED = -1 | Operation failed. **Deprecated from**: 16 |
| USB_DDK_NO_PERM = 201 | No permission. Check that the application has obtained the ohos.permission.ACCESS_DDK_USB permission. **Since:** 14 |
| USB_DDK_INVALID_PARAMETER = 401 | Invalid parameter. Check the validity of the input parameters, including whether the pointer is null and whether the value range is valid. Before API version 16, the value is -2. |
| USB_DDK_MEMORY_ERROR = 27400001 | Memory-related error, including insufficient memory, memory data copy failure, and memory allocation failure. Check whether the available system memory is sufficient and whether the memory operation parameters are correct. Before API version 16, the value is -3. |
| USB_DDK_INVALID_OPERATION = 27400002 | Invalid operation, such as calling an API before the device is initialized or performing an operation in an incorrect state. Check whether the DDK is initialized and whether the API handle is valid. Before API version 16, the value is -4. |
| USB_DDK_NULL_PTR = -5 | Null pointer exception, such as an empty pointer parameter passed in. Check whether the input pointer parameter is valid. **Deprecated Since:** 16 |
| USB_DDK_DEVICE_BUSY = -6 | The device is busy, for example, the device is performing another operation or its resources are occupied. Wait until the device is idle and retry, or release the occupied device resources. **Deprecated Since:** 16 |
| USB_DDK_IO_FAILED = 27400003 | Device I/O operation failed. Check whether the device connection is normal and whether the device supports the operation. **Since:** 14 |
| USB_DDK_TIMEOUT = 27400004 | Transfer timed out. Check whether the device response is normal or increase the timeout period appropriately. Before API version 16, the value is -7. |
