---
title: "OH_PictureNative_MetadataCopyItem"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative-metadatacopyitem
fileName: capi-image-nativemodule-oh-picturenative-metadatacopyitem
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:34"
---
# OH_PictureNative_MetadataCopyItem

```
typedef struct OH_PictureNative_MetadataCopyItem {...} OH_PictureNative_MetadataCopyItem
```

#### 概述

此结构体用于在创建PictureNative对象的深拷贝时指定元数据的拷贝规则。描述如何将元数据从一种类型拷贝到另一种类型。

**起始版本：** 26.0.0

**相关模块：** [Image_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule)

**所在头文件：** [picture_native.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-picture-native-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Image_MetadataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) srcType | 源元数据类型，指定要从源图片中拷贝的元数据类型。 **起始版本：** 26.0.0 |
| [Image_MetadataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) dstType | 目标元数据类型，指定拷贝的元数据在目标图片中存储的类型。 **起始版本：** 26.0.0 |
