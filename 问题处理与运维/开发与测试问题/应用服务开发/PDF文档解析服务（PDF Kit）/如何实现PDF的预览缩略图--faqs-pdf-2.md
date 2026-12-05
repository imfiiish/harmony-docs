---
title: "如何实现PDF的预览缩略图"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-pdf-2
fileName: faqs-pdf-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > PDF文档解析服务（PDF Kit）"
updated: "2026-10-27 03:02:20"
---
# 如何实现PDF的预览缩略图

#### 问题现象

如何展示PDF的预览缩略图，场景为仿照华为文件管理选择的样式展示文件缩略图，尝试过使用WEB加载PDF的网络url路径，但没有对应的效果。

#### 背景知识

- pdfViewManager（PDF预览）中getPagePixelMap：获取对应PDF页面的缩略图，使用Promise异步回调。
  **参数：**
  | 参数名 | 类型 | 必填 | 说明 |
  | --- | --- | --- | --- |
  | pageIndex | number | 是 | 页面索引，0为起始页。 |
  | isSync | boolean | 否 | 是否同步获取PDF页面的缩略图，true：是，false：否，默认值：false。 |
  **返回值：**
  | 类型 | 说明 |
  | --- | --- |
  | Promise<[image.PixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise对象，返回image.PixelMap类型。 |

- pdfService（PDF服务）中getPagePixelMap：获取当前页的图片。
  **返回值：**
  | 类型 | 说明 |
  | --- | --- |
  | [image.PixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap) | 当前页的image.PixelMap类型。 |

#### 解决方案

- 当需要把预览PDF文档的一些页面转化为图片时，调用pdfViewManager（PDF预览）中getPagePixelMap方法实现此功能，参考PDF缩略图转换为图片。
- 当需要PDF文档页面转换为图片，或将页面的指定区域转换为图片时，调用pdfService（PDF服务）中getPagePixelMap，getAreaPixelMapWithOptions或getCustomPagePixelMap方法获取当前页面或者页面区域，这时获取的是image.PixelMap图像类型，参考转换指定页面或指定区域为图片。
