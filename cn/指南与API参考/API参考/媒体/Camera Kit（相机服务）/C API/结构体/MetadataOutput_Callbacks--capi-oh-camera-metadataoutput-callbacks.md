---
title: "MetadataOutput_Callbacks"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-metadataoutput-callbacks
fileName: capi-oh-camera-metadataoutput-callbacks
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:24"
---
# MetadataOutput_Callbacks

```
typedef struct MetadataOutput_Callbacks {...} MetadataOutput_Callbacks
```

#### 概述

元数据输出的回调。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [metadata_output.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-metadata-output-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_MetadataOutput_OnMetadataObjectAvailable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-metadata-output-h#oh_metadataoutput_onmetadataobjectavailable) onMetadataObjectAvailable | 此回调将调用元数据输出结果数据。 |
| [OH_MetadataOutput_OnError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-metadata-output-h#oh_metadataoutput_onerror) onError | 元数据输出错误事件。 |
