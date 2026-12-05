---
title: "删除媒体库资源方法区别"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/media-library-kit-faqs-0002
fileName: media-library-kit-faqs-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 媒体文件管理（Media Library） > 常见问题"
updated: "2026-10-27 03:21:49"
---
# 删除媒体库资源方法区别

**Q：三方应用能否删除图库中的媒体资源，MediaAlbumChangeRequest.removeAssets和MediaAssetChangeRequest.deleteAssets两个方法的区别是什么？**

**A**：三方应用在[申请相册管理模块功能相关权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/photoaccesshelper-preparation#申请相册管理模块功能相关权限)后，可以删除图库中的媒体资源，其中[MediaAssetChangeRequest.deleteAssets](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetchangerequest#deleteassets11)接口是删除图库中的媒体资源，会出现删除弹窗需要用户确认，而[MediaAlbumChangeRequest.removeAssets](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaalbumchangerequest#removeassets11)是指将媒体资源从指定相册中移除，需要和[PhotoAccessHelper.applyChanges](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#applychanges11)接口配合使用，无弹窗提示。上述两种方式执行后媒体资源均会进入回收站。
