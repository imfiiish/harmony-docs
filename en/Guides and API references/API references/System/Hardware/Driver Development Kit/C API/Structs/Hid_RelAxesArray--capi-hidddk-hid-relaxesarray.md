---
title: "Hid_RelAxesArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-relaxesarray
fileName: capi-hidddk-hid-relaxesarray
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:33"
---
# Hid_RelAxesArray

```
typedef struct Hid_RelAxesArray {...} Hid_RelAxesArray
```

#### Overview

Relative axis attribute encoding array, used to store the relative axis attribute information supported by the HID device.

**Since**: 11

**Related module**: [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk)

**Header file:** [hid_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Hid_RelAxes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h#hid_relaxes)* hidRelAxes | Pointer to the array of relative coordinate attribute codes, which points to the array pre-allocated by the caller (must not be a null pointer). The array size must not be smaller than length. |
| uint16_t length | Valid length of the array, which must not exceed the actual length of the hidRelAxes array. |
