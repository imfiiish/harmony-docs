---
title: "Input_DeviceListener"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-devicelistener
fileName: capi-input-input-devicelistener
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# Input_DeviceListener

```
typedef struct Input_DeviceListener {...} Input_DeviceListener
```

#### Overview

Defines the struct for listening for device hot swapping. It is applicable to applications that need to respond to input device connection and disconnection in real time, such as games and music players. By listening for device hot swapping events, applications can update the input status in a timely manner, improving user experience and avoiding exceptions caused by device disconnection.

**Since**: 13

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Input_DeviceAddedCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#input_deviceaddedcallback) deviceAddedCallback | Defines a callback used to receive the device hot-plug event. |
| [Input_DeviceRemovedCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#input_deviceremovedcallback) deviceRemovedCallback | Defines a callback used to receive the device hot-unplug event. |
