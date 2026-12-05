---
title: "ASCF引擎没有自动升级到最新版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-plugin-not-upgraded
fileName: faqs-plugin-not-upgraded
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Plugin"
updated: "2026-11-27 07:14:52"
---
# ASCF引擎没有自动升级到最新版本

**问题现象：**

在手机上无法打开元服务。

**可能原因：**

手机中的com.huawei.hms.ascfruntime的版本可能不是最新的，在打开元服务的时候，其依赖的ascf没有自动升级到最新版本。

**解决措施：**

1. 使用命令“hdc shell bm dump-shared -n com.huawei.hms.ascfruntime”命令查看当前版本号。对照[ASCF运行时的版本说明](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/release-note-ascf-runtime)，确认是否最新的版本号。
2. 如果不是最新版本，可以打开应用市场，把“我的 > 设置 > 自动更新应用”选项设置为“仅WLAN下”或者“WLAN和移动网络”，应用市场就会自动更新ascf引擎了。
