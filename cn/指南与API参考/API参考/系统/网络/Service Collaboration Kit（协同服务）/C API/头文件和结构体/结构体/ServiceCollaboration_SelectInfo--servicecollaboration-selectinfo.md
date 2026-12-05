---
title: "ServiceCollaboration_SelectInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-selectinfo
fileName: servicecollaboration-selectinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Service Collaboration Kit（协同服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:26:37"
---
# ServiceCollaboration_SelectInfo

#### 概述

使用[HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration)触发跨设备互通时，被选择的设备信息。

**起始版本：** 5.0.0(12)

**相关模块：** [ServiceCollaboration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-module)

**所在头文件：** [service_collaboration_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype-1) [serviceFilterType](#servicefiltertype) | 开发者期望的设备能力类型。 |
| char [deviceNetworkId](#devicenetworkid) [[COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdeviceinfo_devicenetworkid_maxlength)] | 被选择的设备network Id。 |
| uint32_t [maxSize](#maxsize) | 能被选中的最大图片数量。 |

#### 结构体成员变量说明

#### deviceNetworkId

```
char ServiceCollaboration_SelectInfo::deviceNetworkId[COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH]
```

**描述**

被选择的设备network Id。

#### maxSize

```
uint32_t ServiceCollaboration_SelectInfo::maxSize
```

**描述**

能被选中的最大图片数量，默认50。

#### serviceFilterType

```
ServiceCollaborationFilterType ServiceCollaboration_SelectInfo::serviceFilterType
```

**描述**

开发者期望的设备能力类型。
