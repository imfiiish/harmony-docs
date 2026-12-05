---
title: "使用云存储上传文件失败，app日志提示“'state':65”，upload进程日志提示“403 Forbidden”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-faq-2
fileName: cloudfoundation-faq-2
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > Cloud Foundation Kit常见问题 > 云存储"
updated: "2026-11-30 07:09:08"
---
# 使用云存储上传文件失败，app日志提示“"state":65”，upload进程日志提示“403 Forbidden”

**问题现象**

使用云存储上传文件失败，出现如下错误提示：

- app日志提示“"state":65”
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/kRBFaiDUQUuk2zF0_tHBmQ/zh-cn_image_0000002826512619.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7CA83E1387C58132600BEB4A298CA9F8B5DA2FF91D18A8A5FCD4E84870D87D1)
- upload进程的日志提示“403 Forbidden”（通过设置“No filters”模式、过滤“C01C50”关键字查找）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/GSjVB1CbRuiki3RNofBkDQ/zh-cn_image_0000002798152624.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2AE13209691FAFB52DF2B777662FBCA8257D9B9909C35781CAFF2F0EC405A2D)

**解决措施**

出现此问题，可按照如下步骤排查和解决：

1. 请确认应用的签名方式正确。当前Cloud Foundation Kit支持[关联注册应用进行自动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto#section6333421192714)和[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)两种方式。
2. 请确认已通过[AuthProvider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudcommon#authprovider)获取用户凭据。未配置用户凭据的情况下，服务端会返回“403 Forbidden”错误。
