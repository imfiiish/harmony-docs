---
title: "设置应用访问限制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-set-apps-restriction
fileName: screentimeguard-set-apps-restriction
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Screen Time Guard Kit（屏幕时间守护服务） > 应用访问限制"
updated: "2026-11-30 07:07:44"
---
# 设置应用访问限制

#### 场景介绍

当管控应用希望限制访问某些特定应用时，可通过调用限制应用访问接口实现。Screen Time Guard Kit会根据传入的应用token以及限制类型，限制用户对指定应用的访问。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/H9l_witCRu6REhMgqsC9Kg/zh-cn_image_0000002826512939.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E13CB0E7A39C1516C274876DF9D69CFDCCE8805C55AD42666A0E1EC5FA14F22)

流程说明：

1. 应用调用设置应用访问限制的接口，拉起健康使用设备查询开发者是否已申请权限，以及用户是否授权。
2. 若开发者没有权限或用户没有授权，则抛出相应错误码。若开发者有权限且用户已授权，则解析参数中传入的限制类型以及token，对应用做限制处理，返回处理结果。

#### 接口说明

限制应用访问的关键接口如下表所示：

| 接口名 | 描述 |
| --- | --- |
| [setAppsRestriction](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#setappsrestriction)(appInfo: [AppInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#appinfo), restrictionType: [RestrictionType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#restrictiontype)): Promise<void> | 设置应用访问限制。限制类型为禁止清单时，对应用数组中的应用做限制；限制类型为许可清单时，对应用数组以外的应用做限制。 |

传入的应用数组为空时，接口行为如下：

- 限制类型为禁止清单时，不对任何应用做限制，该场景相当于没有开启有效管控。
- 限制类型为许可清单时，对系统内置许可清单应用（电话、时钟、联系人、设置、未成年人模式等）、管控发起应用本身、已授权的管控应用之外的所有应用做限制。

对同一个管控应用反复调用该接口做限制（不论许可清单还是禁止清单），均以最新一次的限制生效。传入的应用数组中如果包含无效token，则为参数错误。

#### 开发前提

设置应用访问限制需要申请用户授权，请先参考[请求用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-request-user-auth)章节完成用户授权。

#### 开发步骤

1. 导入相关模块。
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 调用setAppsRestriction，设置应用访问限制。
  ```
  private async restrictApps(appInfo: guardService.AppInfo): Promise<void> {
    try {
      await guardService.setAppsRestriction(appInfo, guardService.RestrictionType.BLOCKLIST_TYPE);
      // ...
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `setAppsRestriction fail, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
