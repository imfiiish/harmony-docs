---
title: "扫码直达跳转失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-faq-2
fileName: scan-faq-2
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Scan Kit（统一扫码服务） > Scan Kit常见问题"
updated: "2026-11-30 07:05:51"
---
# 扫码直达跳转失败

**问题现象**

扫码直达跳转失败。

**解决措施**

请检查App Linking配置是否正确：

1. 检查开发者网站服务器配置是否正确。
2. 检查App Linking中网址域名关联是否正确。
3. 检查应用的module.json5文件中域名关联是否正确。
4. 检查应用的签名是否正确，参考[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

详情参考：App Linking的[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp#faq)。
