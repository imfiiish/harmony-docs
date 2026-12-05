---
title: "How to Properly Manage Media Assets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-asset-management-faq
fileName: medialibrary-asset-management-faq
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit > Media Library Kit FAQs"
updated: "2026-12-02 11:47:31"
---
# How to Properly Manage Media Assets

[Media Library Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-overview) provides media asset management capabilities, allowing you to access and modify media information in albums.

Media Library Kit provides management capabilities only for images and videos. It does not manage audio files.

#### Common Path Representations of Media Assets

Media assets can be represented in different path formats, each corresponding to different meanings and use cases. As unique identifiers of media assets, they can be used in some [media file operations](#standard-media-file-operation-process) during media asset management.

| Type | Format | Example | Description |
| --- | --- | --- | --- |
| URI | file://media/Photo/<ID>/<actual file name without extension>/<displayName> | Image: file://media/Photo/111/IMG_1234567890_123/A.jpg Video: file://media/Photo/222/VID_1234567890_321/B.mp4 | For details about the field definition and usage, see [Media File URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-uri-intro#media-file-uri). |
| Path (media sandbox path) | /data/storage/el2/media/Photo/<ID>/<actual file name without extension>/<displayName> | Image: /data/storage/el2/media/Photo/111/IMG_1234567890_123/A.jpg Video: /data/storage/el2/media/Photo/222/VID_1234567890_321/B.mp4 | The media sandbox path is used by third-party applications to access media assets. |
| Actual path | /storage/cloud/100/files/Photo/<bucket directory>/<actual file name> | Image: /storage/cloud/100/files/Photo/1/IMG_1234567890_123.jpg Video: /storage/cloud/100/files/Photo/2/VID_1234567890_321.mp4 | Actual location where the media asset is stored in the device file system. |

#### Standard Media File Operation Process

| Media File Operation | Standard Implementation |
| --- | --- |
| Obtain | [Obtain media assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-resource-guidelines#obtaining-media-assets) [Obtain image and video thumbnails](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-resource-guidelines#obtaining-an-image-or-video-thumbnail) [Select media assets using Picker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker) |
| Rename | [Rename media assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-resource-guidelines#renaming-a-media-asset) |
| Save to Gallery | [Save media assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton) |
| Operate on media files in user albums | [Add images and videos to user albums](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-useralbum-guidelines#adding-images-or-videos-to-a-user-album) [Obtain images and videos from user albums](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-useralbum-guidelines#obtaining-images-and-videos-in-a-user-album) [Remove images and videos from user albums](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-useralbum-guidelines#removing-images-and-videos-from-a-user-album) |

#### FAQs

#### Can I add, delete, obtain, rename, or move files or folders by modifying generated media library paths or constructing media library paths manually?

No. Media library URIs and paths are virtual paths. They uniquely identify media files by combining certain attributes of media assets. They do not correspond to actual directory levels or physical files. Valid media file operations can be performed only through the internal addressing mechanism of the media library. Using modified or manually constructed media library paths to operate on media files may lead to unexpected file operation results.

The following are common incorrect usage examples. The media library virtual path **/data/storage/el2/media/Photo/111/IMG_1234567890_123/A.jpg** is used as an example.

1. Truncate the generated media path.
  1.1 Delete directory levels from the end of the path. For example:
  - Delete the displayName part: /data/storage/el2/media/Photo/111/IMG_1234567890_123/
  - Delete the actual file name and displayName part: /data/storage/el2/media/Photo/111/
  - Delete other directory levels from the end of the path.
  All of these paths are invalid media library directories and cannot be used to represent the parent directory of a media asset.
  1.2 Delete directory levels from the path. For example:
  - Delete the actual file name: /data/storage/el2/media/Photo/111/A.jpg
  - Delete the ID part: /data/storage/el2/media/Photo/IMG_1234567890_123/A.jpg
  - Delete other directory levels.
  All of these paths are invalid media library directories and cannot represent adding or moving images under a specific directory level.
2. Modify the generated media path.
  2.1 Change **displayName** in the path. For example, replace **A.jpg** with **B.xxx** to obtain **/data/storage/el2/media/Photo/111/IMG_1234567890_123/B.xxx**. This is an invalid media library path and cannot be used to indicate that a new file **B.xxx** is created in the original directory.
  2.2 Change the ID in the path. For example, replace the ID **111** in the path with **1111** to obtain **/data/storage/el2/media/Photo/1111/IMG_1234567890_123/A.jpg**. This is also an invalid media library path and cannot be used to map **A.jpg** whose ID is **111** to another ID **1111**.
  2.3 Change other directory levels in the path.

Paths constructed by truncating or modifying media library directory levels are invalid media library paths. **If add, delete, update, or query APIs, such as fs.stat, fs.lstat, fs.access, fs.open, fs.close, fs.read, fs.write, and fs.unlink, are used on these invalid paths, unexpected results may occur.**

To ensure correctness and stability, always manage media files by following the [standard media file operation process](#standard-media-file-operation-process).
