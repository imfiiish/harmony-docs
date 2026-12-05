---
title: "Hid_KeyCodeArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-keycodearray
fileName: capi-hidddk-hid-keycodearray
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:28"
---
# Hid_KeyCodeArray

```
typedef struct Hid_KeyCodeArray {...} Hid_KeyCodeArray
```

#### Overview

Describes the key code array used to store the key code information supported by an HID device.

**Since**: 11

**Related module**: [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk)

**Header file:** [hid_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Hid_KeyCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h#hid_keycode)* hidKeyCode | Pointer to the array of key value attribute codes, which points to the array pre-allocated by the caller (must not be a null pointer). The array size is not less than length. |
| uint16_t length | Valid length of the array, which does not exceed the actual length of the hidKeyCode array. |
