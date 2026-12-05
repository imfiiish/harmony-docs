---
title: "Camera_AutoDeviceSwitchStatusInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-autodeviceswitchstatusinfo
fileName: capi-oh-camera-camera-autodeviceswitchstatusinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:21"
---
# Camera_AutoDeviceSwitchStatusInfo

```
typedef struct Camera_AutoDeviceSwitchStatusInfo {...} Camera_AutoDeviceSwitchStatusInfo
```

#### 概述

自动设备切换状态信息。

**起始版本：** 13

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool isDeviceSwitched | 设备是否已切换，true表示已切换，false表示未切换。 |
| bool isDeviceCapabilityChanged | 设备功能是否改变，true表示已改变，false表示未改变。 |
