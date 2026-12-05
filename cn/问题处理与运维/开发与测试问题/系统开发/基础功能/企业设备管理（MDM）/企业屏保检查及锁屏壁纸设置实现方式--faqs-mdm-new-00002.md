---
title: "企业屏保检查及锁屏壁纸设置实现方式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-mdm-new-00002
fileName: faqs-mdm-new-00002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 企业设备管理（MDM）"
updated: "2026-10-27 03:22:22"
---
# 企业屏保检查及锁屏壁纸设置实现方式

#### 问题现象

终端是否支持检查屏保是否符合要求，对比企业屏保要求？

#### 背景知识

在企业MDM（移动设备管理）场景中，通常需要通过后台统一下发壁纸文件，确保终端展示一致的内容。HarmonyOS提供了设备设置相关的接口，用于管理锁屏壁纸等系统配置。

#### 解决方案

当前系统不提供独立的“屏保”概念，设置屏保文件即设置锁屏下的壁纸。可以通过MDM提供的[deviceSettings.setUnlockWallpaper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-devicesettings#devicesettingssetunlockwallpaper20)接口设置锁屏壁纸，实现统一屏保内容的下发。
