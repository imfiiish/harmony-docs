---
title: "元服务H5如何调用页面方法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-20
fileName: faqs-technology-20
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:24"
---
# 元服务H5如何调用页面方法

AtomicServiceWeb后续将不再支持[registerJavaScriptProxy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#registerjavascriptproxy)、[runJavaScript](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript)等接口，开发者可以通过JS SDK提供的接口获取相关数据。

|  |  |  |
| --- | --- | --- |
| 图片 | [has.cameraPicker.pick()](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb#hascamerapickerpick) | 拍照或录像。 |
| [has.photoViewPicker.select()](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb#hasphotoviewpickerselect) | 拍照或选择图片。 |  |
| 文件 | [has.filePreview.openPreview()](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb#hasfilepreviewopenpreview) | 预览文件，只支持预览本地文件。 |
| 上传下载 | [has.request.uploadFile()](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb#hasrequestuploadfile) | 上传文件。 |
| [has.request.downloadFile()](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb#hasrequestdownloadfile) | 下载文件 |  |
| 网络 | [has.connection.getNetworkType()](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb#hasconnectiongetnetworktype) | 获取网络状态。 |
| 地理位置 | [has.location.getLocation()](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb#haslocationgetlocation) | 获取当前地理位置。 |

**参考链接**

[AtomicServiceEnhancedWeb组件API](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb)
