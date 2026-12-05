---
title: "运动健康App数据云同步"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-cloudsync
fileName: health-cloudsync
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Phone/Tablet应用开发"
updated: "2026-11-30 07:09:23"
---
# 运动健康App数据云同步

#### 场景介绍

为了保障生态应用数据的实时性，当运动健康App数据未能及时同步到云端时，生态App应用在获得用户授权的前提下，通过让用户主动触发数据同步的操作，以达到用户数据实时上云的目的，便于能够从Health Service Kit云及时获取到用户最新的运动健康数据。

#### OAuth权限

联盟卡片申请的权限名称：数据同步 > 手动数据同步

| 权限 | 权限描述 |
| --- | --- |
| https://www.huawei.com/healthkit/huaweihealthdata.cloudsync | 允许触发华为运动健康应用同步个人数据到云（基于华为运动健康应用的数据同步管理设置）。 |

该权限仅企业开发者账号可见。

#### 接口说明

| 接口名 | 描述 |
| --- | --- |
| [syncAll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstoresyncall)(): Promise<void> | 用户主动触发数据同步。 |

#### 开发前检查

- 完成[申请运动健康服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-apply)与[配置Client ID](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-configuration-client-id)。
- 接口首次调用前，需先使用[init](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstoreinit)方法进行初始化。
- 需先通过[用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-add-permissions#用户授权)接口引导用户授权，参见[AuthorizationRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#authorizationrequest)中scopes参数。用户授权数据同步权限后，才可调用手动数据同步接口。
- 错误码请参考[ArkTS API错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-healthservice)，常见问题请参考[Health Service Kit常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-faqs)。

#### 开发步骤

1. 导入运动健康服务功能模块及相关公共模块。
  ```
  import { healthStore } from '@kit.HealthServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 调用[syncAll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstoresyncall)方法同步数据，并处理返回结果。
  ```
  try {
    await healthStore.syncAll();
    hilog.info(0x0000, 'testTag', 'Succeeded in synchronizing data.');
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to synchronize data. Code: ${err.code}, message: ${err.message}`);
  }
  ```
