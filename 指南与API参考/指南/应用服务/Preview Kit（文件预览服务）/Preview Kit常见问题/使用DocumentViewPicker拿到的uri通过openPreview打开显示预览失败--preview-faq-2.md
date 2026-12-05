---
title: "使用DocumentViewPicker拿到的uri通过openPreview打开显示预览失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/preview-faq-2
fileName: preview-faq-2
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Preview Kit（文件预览服务） > Preview Kit常见问题"
updated: "2026-11-30 07:07:39"
---
# 使用DocumentViewPicker拿到的uri通过openPreview打开显示预览失败

DocumentViewPicker拿到的文件uri应用仅有临时权限，该权限无法分享给预览，导致预览失败。可先对uri[持久化权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/file-persistpermission)，然后再采用openPreview打开文件；或者可以先将文件拷贝至应用沙箱内，再预览沙箱内文件。
