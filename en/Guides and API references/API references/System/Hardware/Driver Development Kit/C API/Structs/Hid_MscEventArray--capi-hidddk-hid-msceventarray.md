---
title: "Hid_MscEventArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-msceventarray
fileName: capi-hidddk-hid-msceventarray
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:38"
---
# Hid_MscEventArray

```
typedef struct Hid_MscEventArray {...} Hid_MscEventArray
```

#### Overview

Array of other special event attributes, used to store the special event information supported by the HID device.

**Since**: 11

**Related module**: [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk)

**Header file:** [hid_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Hid_MscEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h#hid_mscevent)* hidMscEvent | Pointer to the array of other special event attribute codes. The array is pre-allocated by the caller (must not be a null pointer), and its size is not less than length. |
| uint16_t length | Valid length of the array, which does not exceed the actual length of the hidMscEvent array. |
