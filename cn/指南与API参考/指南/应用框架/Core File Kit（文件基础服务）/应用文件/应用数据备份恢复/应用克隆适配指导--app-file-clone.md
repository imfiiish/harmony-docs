---
title: "应用克隆适配指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-file-clone
fileName: app-file-clone
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Core File Kit（文件基础服务） > 应用文件 > 应用数据备份恢复"
updated: "2026-11-30 07:11:15"
---
# 应用克隆适配指导

#### 简介

用户在日常换机过程中，需要将一台设备的数据备份并发送到另一台设备上进行恢复，以完成跨设备的数据迁移，此时需要使用克隆工具（"数据克隆"应用）。接入克隆工具时，应用需实现备份恢复接口[BackupExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-application-backupextensionability#backupextensionability)，在onBackup中实现数据备份，在onRestore中实现数据恢复。若应用未实现BackupExtensionAbility，克隆过程将仅迁移旧设备上的应用，而不迁移应用数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/_6tbZqvaS06EUhBESk2xKg/zh-cn_image_0000002798151836.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=C673901A6A12EB4E5EF34DAD5E7DF694924F93786B842FC621140159E88F9CEF)

#### 约束与限制

克隆调试应用时，新旧设备均需安装该应用。否则，系统将判定为恶意应用，导致克隆失败。

#### 适配指导

API version 12开始，三方应用接入克隆只需要接入备份恢复能力即可，接入指导： **[应用接入数据备份恢复](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-file-backup-extension)**。
