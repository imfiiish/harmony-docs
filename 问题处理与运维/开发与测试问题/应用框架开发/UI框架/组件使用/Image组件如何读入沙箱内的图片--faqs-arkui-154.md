---
title: "Image组件如何读入沙箱内的图片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-154
fileName: faqs-arkui-154
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:30"
---
# Image组件如何读入沙箱内的图片

Image组件不能直接传入应用沙箱路径，需要传入应用沙箱URI。

1. 参考fileUri模块示例代码，获取文件的沙箱路径。
2. 然后调用fileUri.getUriFromPath方法将沙箱路径转化为沙箱URI，传入之后即可正常显示沙箱图片。

**参考链接**

[@ohos.file.fileuri (文件URI)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fileuri)
