---
title: "Image_NativeModule"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule
fileName: capi-image-nativemodule
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 模块"
updated: "2026-11-30 07:15:43"
---
# Image_NativeModule

#### 概述

提供图片处理的相关能力，包括图片编解码、从Native层获取图片数据等。

使用该模块的接口，无需通过JS接口导入，可直接使用NDK完成功能开发。

开发者可根据实际的开发需求，参考对应的开发指南及样例：

- 使用Image_NativeModule完成图片解码
- 使用Image_NativeModule完成多图对象解码
- 使用Image_NativeModule完成图片接收
- 使用Image_NativeModule完成位图操作
- 使用Image_NativeModule完成图片编码
- 使用Image_NativeModule完成多图对象编码

**起始版本：** 12

#### 文件汇总

| 名称 | 描述 |
| --- | --- |
| [image_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-common-h) | 声明图像接口使用的公共枚举和结构体。 |
| [image_native.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-native-h) | 声明图像的剪裁矩形、大小和组件数据的接口函数。 |
| [image_packer_native.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-packer-native-h) | 图片编码API。 |
| [image_receiver_native.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-receiver-native-h) | 声明从native层获取图片数据的方法。 |
| [image_source_native.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-native-h) | 图片解码API。 |
| [picture_native.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-picture-native-h) | 提供获取picture数据和信息的API。 |
| [pixelmap_native.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-pixelmap-native-h) | 访问Pixelmap的API。 |
