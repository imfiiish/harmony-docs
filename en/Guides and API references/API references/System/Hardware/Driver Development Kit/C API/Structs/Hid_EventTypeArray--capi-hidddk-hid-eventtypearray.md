---
title: "Hid_EventTypeArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-eventtypearray
fileName: capi-hidddk-hid-eventtypearray
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:27"
---
# Hid_EventTypeArray

```
typedef struct Hid_EventTypeArray {...} Hid_EventTypeArray
```

#### Overview

Defines an array of event type codes used to store the event type information supported by a HID device.

**Since**: 11

**Related module**: [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk)

**Header file:** [hid_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Hid_EventType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h#hid_eventtype)* hidEventType | Pointer to the event type code array, which points to the array pre-allocated by the caller (must not be a null pointer). The array size is not less than length. |
| uint16_t length | Valid length of the array, which does not exceed the actual length of the hidEventType array. |
