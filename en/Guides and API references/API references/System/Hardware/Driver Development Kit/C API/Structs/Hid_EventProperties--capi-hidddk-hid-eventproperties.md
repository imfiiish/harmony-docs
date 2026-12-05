---
title: "Hid_EventProperties"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-eventproperties
fileName: capi-hidddk-hid-eventproperties
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:40"
---
# Hid_EventProperties

```
typedef struct Hid_EventProperties {...} Hid_EventProperties
```

#### Overview

Device event attributes, including the attribute encoding and value ranges of various event attributes such as event types, key values, absolute coordinates, and relative coordinates. Used for attribute configuration of HID devices, and applicable to scenarios that require fine-grained management of input events. Before using the struct, initialize all member variables according to the HID device specification.

**Since**: 11

**Related module**: [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk)

**Header file:** [hid_ddk_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hid-ddk-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| struct [Hid_EventTypeArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-eventtypearray) hidEventTypes | Event type attribute encoding array, which contains the set of event types supported by the device and is used to configure the events that the HID device can trigger. |
| struct [Hid_KeyCodeArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-keycodearray) hidKeys | Key code attribute encoding array, which contains the set of key codes supported by the device and is used to configure the key functions supported by the HID device. |
| struct [Hid_AbsAxesArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-absaxesarray) hidAbs | Absolute coordinates attribute encoding array, which is used to configure absolute coordinate input (for example, touchscreens and joysticks). |
| struct [Hid_RelAxesArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-relaxesarray) hidRelBits | Relative coordinates attribute encoding array, which is used to configure relative coordinate input (for example, mouse movement). |
| struct [Hid_MscEventArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk-hid-msceventarray) hidMiscellaneous | Miscellaneous special event attribute encoding array, which is used to configure special input events (for example, scanning and gestures). |
| int32_t hidAbsMax[64] | Maximum value of the absolute coordinates attribute. Each array element corresponds to a coordinate axis by index and must be no less than the minimum value of the corresponding axis. |
| int32_t hidAbsMin[64] | Minimum value of the absolute coordinates attribute. Each array element corresponds to a coordinate axis by index and must be no greater than the maximum value of the corresponding axis. |
| int32_t hidAbsFuzz[64] | Fuzz value of the absolute coordinates attribute. Each array element corresponds to a coordinate axis by index and is used to define the fuzz tolerance of input events. It is recommended that this value not exceed the coordinate range. |
| int32_t hidAbsFlat[64] | Flat value of the absolute coordinates attribute. Each array element corresponds to a coordinate axis by index and is used to define the flat range of the input event dead zone (values within this range do not trigger event reporting). It is recommended that this value not exceed the fuzz value. |
