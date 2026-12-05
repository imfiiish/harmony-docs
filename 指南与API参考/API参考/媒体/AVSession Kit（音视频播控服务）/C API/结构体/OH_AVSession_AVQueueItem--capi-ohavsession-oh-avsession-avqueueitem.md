---
title: "OH_AVSession_AVQueueItem"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession-oh-avsession-avqueueitem
fileName: capi-ohavsession-oh-avsession-avqueueitem
lang: cn
section: "指南与API参考 > API参考 > 媒体 > AVSession Kit（音视频播控服务） > C API > 结构体"
updated: "2026-11-30 07:15:58"
---
# OH_AVSession_AVQueueItem

```
typedef struct OH_AVSession_AVQueueItem {...} OH_AVSession_AVQueueItem
```

#### 概述

音视频队列元素的定义。

**起始版本：** 23

**相关模块：** [OHAVSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession)

**所在头文件：** [native_avqueueitem.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avqueueitem-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t itemId | 资源ID。 |
| [OH_AVSession_AVMediaDescription](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohavsession-oh-avsession-avmediadescription) *description | 媒体项信息。 |
