---
title: "使用request.uploadFile进行多文件上传，后台未收到文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-29
fileName: faq-basics-service-kit-29
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:24"
---
# 使用request.uploadFile进行多文件上传，后台未收到文件

#### 问题现象

多文件上传场景下使用[request.uploadFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request#requestuploadfile9-1)，后台服务未收到文件，如何排查？

#### 解决方案

- 检查是否调用request.uploadFile时，文件不存在于应用缓存文件路径下。
- 检查是否UploadConfig配置参数中文件的uri不是"internal://cache/"的形式。
- 检查是否后台服务将接收文件参数设置为"MultipartFile[] file"，如果后端服务接口定义接收文件参数设置为"MultipartFile[] file"，则不应使用request.uploadFile，可以使用request.agent.create或者三方库@ohos/axios进行多文件上传。
