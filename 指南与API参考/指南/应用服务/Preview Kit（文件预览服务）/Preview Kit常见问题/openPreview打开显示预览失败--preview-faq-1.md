---
title: "openPreview打开显示预览失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/preview-faq-1
fileName: preview-faq-1
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Preview Kit（文件预览服务） > Preview Kit常见问题"
updated: "2026-11-30 07:07:11"
---
# openPreview打开显示预览失败

Preview Kit的[openPreview](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/preview-arkts#openpreview)接口在传入文件预览信息时，当前仅支持传入文件的[uri](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/user-file-uri-intro)，不支持传入文件的沙箱路径。

如果调用openPreview接口后，显示预览失败，请检查传入的是否为uri并且检查传入的uri是否存在。
