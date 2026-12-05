---
title: "AVSession_OutputDeviceInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession-avsession-outputdeviceinfo
fileName: capi-ohavsession-avsession-outputdeviceinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVSession Kit（音视频播控服务） > C API > 结构体"
updated: "2026-11-30 07:16:07"
---
# AVSession_OutputDeviceInfo

```
typedef struct AVSession_OutputDeviceInfo {...} AVSession_OutputDeviceInfo
```

#### 概述

输出设备信息的定义。

**起始版本：** 23

**相关模块：** [OHAVSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession)

**所在头文件：** [native_deviceinfo.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-deviceinfo-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t size | 设备信息数组的大小，表示deviceInfos数组的元素数量。 |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) **deviceInfos | 指向设备信息数组的指针，数组长度由size字段指定。 |
