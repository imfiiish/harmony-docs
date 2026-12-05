---
title: "Input_DeviceInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input-input-deviceinfo
fileName: capi-input-input-deviceinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# Input_DeviceInfo

```
typedef struct Input_DeviceInfo Input_DeviceInfo
```

#### 概述

输入设备信息，用于描述输入设备的基本信息和能力特征，包括设备类型、设备ID等属性。开发者可以通过此结构体获取和管理输入设备的详细信息，便于设备识别和配置管理。

**起始版本：** 13

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

**所在头文件：** [oh_input_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h)

**相关接口：**

| 名称 | 描述 |
| --- | --- |
| [OH_Input_CreateDeviceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createdeviceinfo) | 创建输入设备信息的对象。通过调用[OH_Input_DestroyDeviceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroydeviceinfo)销毁输入设备信息的对象。 |
| [OH_Input_DestroyDeviceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroydeviceinfo) | 销毁输入设备信息的对象。 |
