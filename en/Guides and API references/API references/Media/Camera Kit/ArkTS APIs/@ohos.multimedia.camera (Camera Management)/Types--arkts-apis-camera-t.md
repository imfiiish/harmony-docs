---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-t
fileName: arkts-apis-camera-t
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:44"
---
# Types

The initial APIs of this module are supported since API version 23. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### ImageType

type ImageType = image.Image | image.Picture

Defines the image container type, which is used to obtain full-quality images or uncompressed images (YUV).

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Type | Description |
| --- | --- |
| [image.Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image) | Image container type that obtains full-quality images. |
| [image.Picture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-picture) | Image container type that obtains uncompressed images (YUV). |
