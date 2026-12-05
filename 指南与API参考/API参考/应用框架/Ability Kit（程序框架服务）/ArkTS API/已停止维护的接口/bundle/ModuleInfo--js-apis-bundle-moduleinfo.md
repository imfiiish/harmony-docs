---
title: "ModuleInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundle-moduleinfo
fileName: js-apis-bundle-moduleinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 已停止维护的接口 > bundle"
updated: "2026-11-30 07:23:52"
---
# ModuleInfo

应用程序的模块信息。

本模块首批接口从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

从API version 9开始，该模块不再维护，建议使用[bundleManager-HapModuleInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-hapmoduleinfo)替代。

#### ModuleInfo(deprecated)

从API version 7开始支持，从API version 9开始废弃，建议使用[bundleManager-HapModuleInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-hapmoduleinfo#hapmoduleinfo-1)替代。

**系统能力：** SystemCapability.BundleManager.BundleFramework

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| moduleName | string | 是 | 否 | 模块名称。 |
| moduleSourceDir | string | 是 | 否 | 安装目录。不能拼接路径访问资源文件，请使用[@ohos.resourceManager (资源管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-resource-manager)访问资源。 |
