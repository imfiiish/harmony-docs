---
title: "Input_DeviceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-deviceinfo
fileName: capi-input-input-deviceinfo
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# Input_DeviceInfo

```
typedef struct Input_DeviceInfo Input_DeviceInfo
```

#### Overview

Defines input device information, which is used to describe the basic information and capability characteristics of an input device, including attributes such as the device type and device ID. You can use this struct to obtain and manage detailed information about input devices, facilitating device identification and configuration management.

**Since**: 13

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

**Related APIs**:

| Name | Description |
| --- | --- |
| [OH_Input_CreateDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createdeviceinfo) | Creates a **deviceInfo** object. You can call [OH_Input_DestroyDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroydeviceinfo) to destroy a **deviceInfo** object. |
| [OH_Input_DestroyDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroydeviceinfo) | Destroys a **deviceInfo** object. |
