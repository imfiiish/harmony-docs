---
title: "DeviceManager"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-devicemanager
fileName: capi-devicemanager
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Distributed Service Kit（分布式管理服务） > C API > 模块"
updated: "2026-11-30 07:25:57"
---
# DeviceManager

#### 概述

分布式设备管理模块，用于获取可信设备和本地设备的基本信息。可信设备指已通过设备认证建立信任关系的设备，基本信息包括设备名称、设备类型、设备标识、设备状态等。该模块提供设备发现、设备绑定、设备信息查询、设备状态监听等功能，适用于分布式跨设备协同、设备互联等场景，实现业务协同与数据共享。

开发者可通过该模块提供的接口获取设备信息，完成分布式设备管理相关的开发任务。模块设计逻辑和使用说明，请参见[分布式设备管理开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicemanager-guidelines)。

**起始版本：** 20

#### 文件汇总

| 名称 | 描述 |
| --- | --- |
| [oh_device_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-device-manager-h) | 提供访问可信设备和本地设备信息的接口。 |
| [oh_device_manager_err_code.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-device-manager-err-code-h) | 声明设备管理模块错误码信息。 |
