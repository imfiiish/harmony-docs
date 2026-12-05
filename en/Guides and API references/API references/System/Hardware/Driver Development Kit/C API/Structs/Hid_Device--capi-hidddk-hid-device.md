---
title: "Hid_Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-device
fileName: capi-hidddk-hid-device
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:24"
---
# Hid_Device

```
typedef struct Hid_Device {...} Hid_Device
```

#### Overview

Basic device information that represents the basic attributes of an HID device, such as its name, vendor ID, and product ID. It is used as the device identifier when creating and operating an HID device.

**Since**: 11

**Related module**: [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk)

**Header file:** [hid_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* deviceName | Pointer to the device name. The maximum length is 128 characters, and the value cannot be NULL. An error is returned if the length is exceeded or the value is NULL. |
| uint16_t vendorId | Vendor ID. |
| uint16_t productId | Product ID. |
| uint16_t version | Version number. |
| uint16_t bustype | Bus type. For the value meanings, refer to the bus type definitions in the standard HID protocol. |
| Hid_DeviceProp* properties | Device properties. Check whether the pointer is null before use. This pointer is valid only while the Hid_Device object is valid and must not be released manually. |
| uint16_t propLength | Number of device properties, indicating the number of valid elements in the properties array. Note: Use this value as the boundary condition when traversing the array. This value may be 0. |
