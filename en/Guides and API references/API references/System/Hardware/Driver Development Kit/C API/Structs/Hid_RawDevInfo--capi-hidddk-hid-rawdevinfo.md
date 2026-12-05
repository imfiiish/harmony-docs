---
title: "Hid_RawDevInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-rawdevinfo
fileName: capi-hidddk-hid-rawdevinfo
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:40"
---
# Hid_RawDevInfo

```
typedef struct Hid_RawDevInfo {...} Hid_RawDevInfo
```

#### Overview

Describes the raw HID device information, including key identification information such as the bus type, vendor ID, and product ID. Developers can use this struct to identify and distinguish different HID devices, typically for device identification, device matching, and device filtering.

**Since**: 18

**Related module**: [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk)

**Header file:** [hid_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t busType | Bus type, used to identify the physical connection mode of the HID device. |
| uint16_t vendor | Vendor ID. |
| uint16_t product | Product ID. |
