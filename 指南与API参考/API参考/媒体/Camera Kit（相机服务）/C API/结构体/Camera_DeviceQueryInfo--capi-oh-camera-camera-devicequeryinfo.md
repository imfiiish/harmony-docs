---
title: "Camera_DeviceQueryInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-devicequeryinfo
fileName: capi-oh-camera-camera-devicequeryinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:15:58"
---
# Camera_DeviceQueryInfo

```
typedef struct Camera_DeviceQueryInfo {...} Camera_DeviceQueryInfo
```

#### 概述

相机设备的查询信息。

**起始版本：** 23

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| Camera_Type* cameraType | 相机类型属性列表。 |
| uint32_t cameraTypeSize | 相机类型属性列表的大小。 |
| [Camera_Position](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h#camera_position) cameraPosition | 相机位置属性。 |
| [Camera_Connection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h#camera_connection) connectionType | 相机连接类型属性。 |
