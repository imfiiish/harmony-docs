---
title: "应用安装卸载与更新开发指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/application-package-install-uninstall
fileName: application-package-install-uninstall
lang: cn
section: "开发与测试 > 入门与准备 > 基础入门 > 开发基础知识 > 应用程序包基础知识 > 应用程序包安装卸载与更新"
updated: "2026-11-30 07:04:51"
---
# 应用安装卸载与更新开发指导

本章节介绍应用程序包的安装卸载流程和两种更新方式。

#### 应用程序包的安装卸载

开发者可以通过调试命令安装和卸载应用，安装应用命令参考bm工具中的[install](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool#安装命令install)，卸载应用命令参考bm工具中的[uninstall](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool#卸载命令uninstall)，详情参见[编译发布与上架部署流程图](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/application-package-structure-stage#发布态包结构)。

**图1** 应用程序包安装和卸载流程（开发者）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/2BhWKzNaTeC9dDMWda29-w/zh-cn_image_0000002826630643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121321Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA570C0D34C35B641B0E68C7D303E86D626DC91424E5F35E40D067935F4A84C3)

应用上架应用市场后，终端设备用户可在设备上通过应用市场安装应用。

**图2** 应用程序包安装和卸载流程（终端设备用户）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Dk3oNCM1R0WUkGVVy57IRw/zh-cn_image_0000002826510701.png?HW-CC-KV=V1&HW-CC-Date=20261205T121321Z&HW-CC-Expire=31536000000&HW-CC-Sign=0091D6FA2815767021616BC2A8F7F60402C1557A5B2A0ABB67C7EC1C9DBDFBAF)

#### 应用程序包的更新

对于开发者，应用程序包的更新，首先需要更新[app.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/app-configuration-file)中的versionCode版本号字段，通过DevEco Studio打包后在应用市场发布，发布流程与首次发布一致。对于终端设备用户，新版本发布后，可以通过以下两种方式更新应用程序包。

- 应用市场内更新：应用市场通知用户该应用有新版本，用户根据通知到应用市场（客户端）进行升级。
- 应用内检测升级：开发者根据检测应用新版本实现版本更新提醒功能，应用启动完成或用户在应用中主动检查新版本时，会弹出升级对话框，用户根据对话框提示升级。
