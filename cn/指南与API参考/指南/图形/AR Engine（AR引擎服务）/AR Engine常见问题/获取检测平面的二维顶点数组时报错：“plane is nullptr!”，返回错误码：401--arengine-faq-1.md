---
title: "获取检测平面的二维顶点数组时报错：“plane is nullptr!”，返回错误码：401"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-faq-1
fileName: arengine-faq-1
lang: cn
section: "指南与API参考 > 指南 > 图形 > AR Engine（AR引擎服务） > AR Engine常见问题"
updated: "2026-11-30 07:04:54"
---
# 获取检测平面的二维顶点数组时报错：“plane is nullptr!”，返回错误码：401

#### 现象描述

调用[HMS_AREngine_ARPlane_GetPolygonSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#hms_arengine_arplane_getpolygonsize)获取检测到平面的二维顶点数组大小时报错：“plane is nullptr!”，返回错误码：401。

#### 可能原因

初次打开应用还未识别到平面，调用[HMS_AREngine_ARSession_GetAllTrackables](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#hms_arengine_arsession_getalltrackables)获取的可跟踪对象列表为空，导致后续[HMS_AREngine_ARTrackableList_AcquireItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#hms_arengine_artrackablelist_acquireitem)获取对应索引的对象也为空，使用前未做有效性判断，使用时出现无效参数错误。

#### 处理步骤

开发者从AR Engine获取平面之后需判断其有效性后使用，例如，进行非空判断。
