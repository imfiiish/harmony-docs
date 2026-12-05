---
title: "Camera_ControlCenterStatusInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-controlcenterstatusinfo
fileName: capi-oh-camera-camera-controlcenterstatusinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:21"
---
# Camera_ControlCenterStatusInfo

```
typedef struct Camera_ControlCenterStatusInfo {...} Camera_ControlCenterStatusInfo
```

#### 概述

控制器效果激活状态信息。

**起始版本：** 20

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Camera_ControlCenterEffectType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h#camera_controlcentereffecttype) effectType | 控制器效果类型。 |
| bool isActive | 控制器是否激活。true表示激活，false表示未激活。 |
