---
title: "VideoProcessing_ColorSpaceInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-videoprocessing-videoprocessing-colorspaceinfo
fileName: capi-videoprocessing-videoprocessing-colorspaceinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Kit（媒体服务） > C API > 结构体"
updated: "2026-11-30 07:16:27"
---
# VideoProcessing_ColorSpaceInfo

```
typedef struct VideoProcessing_ColorSpaceInfo {...} VideoProcessing_ColorSpaceInfo
```

#### 概述

视频颜色空间信息数据结构。

**参考：** [OH_VideoProcessing_IsColorSpaceConversionSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_iscolorspaceconversionsupported)

**起始版本：** 12

**相关模块：** [VideoProcessing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-videoprocessing)

**所在头文件：** [video_processing_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-processing-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t metadataType | 视频元数据类型，参考[OH_NativeBuffer_MetadataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype)。 |
| int32_t colorSpace | 视频颜色空间类型，参考[OH_NativeBuffer_ColorSpace](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace)。 |
| int32_t pixelFormat | 视频像素格式，参考[OH_NativeBuffer_Format](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_format)。 |
