---
title: "OverlayModuleInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-overlaymoduleinfo
fileName: js-apis-bundlemanager-overlaymoduleinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 接口依赖的元素及定义 > bundleManager"
updated: "2026-11-30 07:23:56"
---
# OverlayModuleInfo

OverlayModuleInfo信息，可以通过[overlay.getOverlayModuleInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-overlay#overlaygetoverlaymoduleinfo)接口获取当前应用中具有overlay特征模块的OverlayModuleInfo信息。

本模块首批接口从API version 10开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### 导入模块

```
import { overlay } from '@kit.AbilityKit';
```

#### OverlayModuleInfo

**系统能力：** SystemCapability.BundleManager.BundleFramework.Core

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| bundleName | string | 是 | 否 | overlay特征模块所属应用的bundle名称。 |
| moduleName | string | 是 | 否 | overlay特征模块名称。 |
| targetModuleName | string | 是 | 否 | overlay特征模块作用目标的模块名称，表示当前overlay包的资源需要替换生效的模块名称。 |
| priority | number | 是 | 否 | overlay特征模块的优先级。取值为整数，取值范围：[1, 100]，数值越大优先级越高。 |
| state | number | 是 | 否 | overlay特征模块的禁用启用状态。取值为整数，取值范围：[0, 2]，0代表禁用状态，1代表启用状态，2代表无效状态。 |
