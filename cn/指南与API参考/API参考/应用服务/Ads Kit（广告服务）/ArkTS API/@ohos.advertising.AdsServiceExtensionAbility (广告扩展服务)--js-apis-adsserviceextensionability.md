---
title: "@ohos.advertising.AdsServiceExtensionAbility (广告扩展服务)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-adsserviceextensionability
fileName: js-apis-adsserviceextensionability
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Ads Kit（广告服务） > ArkTS API"
updated: "2026-11-30 07:16:51"
---
# @ohos.advertising.AdsServiceExtensionAbility (广告扩展服务)

本模块为设备厂商提供广告扩展能力，设备厂商可自主实现请求广告的回调。

本模块首批接口从API version 11开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### 约束限制

为保障系统安全性和稳定性，防止 AdsServiceExtensionAbility 滥用系统资源，系统对其能力进行管控，不支持以下模块的引用：

- @ohos.multimedia.camera (相机管理)
- @ohos.file.photoAccessHelper (相册管理模块)
- @ohos.telephony.sim (SIM卡管理)
- @ohos.telephony.sms (短信服务)
- @ohos.contact (联系人)

#### 导入模块

```
import { RespCallback } from '@kit.AdsKit';
```

#### RespCallback

(respData: Map<string, Array<advertising.Advertisement>>): void

广告请求回调。

**系统能力：** SystemCapability.Advertising.Ads

**参数：**

| **名称** | **类型** | 必填 | 说明 |
| --- | --- | --- | --- |
| respData | Map<string, Array<advertising.[Advertisement](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-advertisement#advertisement)>> | 是 | 广告请求回调数据，是以广告位ID为键，存储请求到的广告内容的映射集合。 |

**示例：**

```
import { advertising, RespCallback } from '@kit.AdsKit';

function setRespCallback(respCallback: RespCallback) {
  const respData: Map<string, Array<advertising.Advertisement>> = new Map();
  // 设置广告返回数据
  // ...
  respCallback(respData);
}
```
