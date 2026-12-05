---
title: "如何添加保活应用名单"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-mdm-9
fileName: faqs-mdm-9
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 企业设备管理（MDM）"
updated: "2026-10-27 03:22:20"
---
# 如何添加保活应用名单

#### 问题现象

MDM应用中如何添加保活应用名单，添加过程中需要注意些什么事项。

#### 解决方案

MDM Kit提供了[applicationManager.addKeepAliveApps14+](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageraddkeepaliveapps14)接口可以添加保活应用名单，其中bundleNames参数为指定需要添加至保活名单的应用，最大支持5个。使用添加保活应用名单接口过程中，常见注意事项：

- 安装在普通用户下且应用需要参考应用接入状态栏，通过最小化系统托盘实现应用后台保活。
- 如果将应用添加至应用禁止运行名单applicationManager.addDisallowedRunningBundlesSync，就不能将应用添加至保活应用名单。
- 保活机制中会检测extensionAbilities中是否有type为statusBarView的类型，需要在module.json5中添加。如果目标应用仅添加了状态栏图标但未实现StatusBarViewExtensionAbility，调用addKeepAliveApps接口会报错Code:9201005，提示“Add keep alive applications failed. Application does not have status bar ability.”。
- addKeepAliveApps接口仅在PC设备上生效（PC设备有状态栏）。如果需要在Phone/Tablet设备上实现类似功能，可以调用applicationManager.addUserNonStopApps22+或者applicationManager.addFreezeExemptedApps22+接口。
