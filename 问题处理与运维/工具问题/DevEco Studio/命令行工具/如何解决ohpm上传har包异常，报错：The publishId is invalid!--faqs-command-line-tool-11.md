---
title: "如何解决ohpm上传har包异常，报错：The publishId is invalid!"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-command-line-tool-11
fileName: faqs-command-line-tool-11
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 命令行工具"
updated: "2026-11-19 01:48:42"
---
# 如何解决ohpm上传har包异常，报错：The publishId is invalid!

1. 请登录ohpm-repo私仓管理页面，重新复制下最新的发布码。获取发布码操作请参考以下文档：使用命令行工具发布
2. 重新执行命令“ohpm config set publish_id发布码”，执行后请检查下.ohpmrc文件中的publish_id是否同步更新。
3. 重新上传har包。
