---
title: "Types"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-t
fileName: arkts-apis-camera-t
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > ArkTS API > @ohos.multimedia.camera (相机管理)"
updated: "2026-11-30 07:16:29"
---
# Types

本模块首批接口从API version 23开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### ImageType

type ImageType = image.Image | image.Picture

图片容器类型，用于获取全质量图和未压缩图(YUV)。

**元服务API：** 从API version 23开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Multimedia.Camera.Core

| 类型 | 说明 |
| --- | --- |
| [image.Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-image) | 图片容器类型，用于获取全质量图。 |
| [image.Picture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-picture) | 图片容器类型，用于获取未压缩图(YUV)。 |
