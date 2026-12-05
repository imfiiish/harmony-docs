---
title: "@ohos.customization.customConfig (定制配置)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-customization-customconfig
fileName: js-apis-customization-customconfig
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > ArkTS API > 其他"
updated: "2026-11-30 07:26:16"
---
# @ohos.customization.customConfig (定制配置)

本模块接口为应用提供定制配置的获取能力，如渠道号等。

本模块首批接口从API version 12开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### 导入模块

```
import { customConfig } from '@kit.BasicServicesKit';
```

#### customConfig.getChannelId

getChannelId(): string

获取应用的预装渠道号。

**元服务API：** 从API version 13开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Customization.CustomConfig

**返回值：**

| 类型 | 说明 |
| --- | --- |
| string | 渠道号 |

**示例：**

```
import { customConfig } from '@kit.BasicServicesKit';

let channelId: string = customConfig.getChannelId();
console.info('app channelId is ' + channelId);
```
