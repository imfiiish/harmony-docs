---
title: "FG_ImageInfo_VK"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-info-vk
fileName: fg-image-info-vk
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_ImageInfo_VK

#### Overview

Describes the input and output image information for frame generation.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_vk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-vk-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FG_Image_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_image_vk)* [image](#image) | Pointer to an [FG_Image_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_image_vk) object. The image instance is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk). |
| [FG_ImageSync_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-sync-vk) [initialSync](#initialsync) | Synchronization status of an image before [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) is executed. |
| [FG_ImageSync_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-sync-vk) [finalSync](#finalsync) | Synchronization status of an image after [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) is executed. |

#### Struct Member Variable Description

#### finalSync

```
FG_ImageSync_VK FG_ImageInfo_VK::finalSync
```

**Description**

Synchronization status of an image after [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) is executed.

#### image

```
FG_Image_VK* FG_ImageInfo_VK::image
```

**Description**

Pointer to an [FG_Image_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_image_vk) object. The image instance is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk).

#### initialSync

```
FG_ImageSync_VK FG_ImageInfo_VK::initialSync
```

**Description**

Synchronization status of an image before [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) is executed.
