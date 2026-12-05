---
title: "删除策略"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-remove-guard-strategy
fileName: screentimeguard-remove-guard-strategy
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Screen Time Guard Kit（屏幕时间守护服务） > 守护策略管理"
updated: "2026-11-30 07:08:52"
---
# 删除策略

#### 场景介绍

当管控应用希望删除现有的屏幕时间守护规则时，可以调用删除管控策略的接口。根据参数中传入的策略名删除对应的策略。一旦策略被删除，系统将不再根据该规则对用户的屏幕使用行为进行管控。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/0sZ3HkdLTpONxQW4Vkrt8Q/zh-cn_image_0000002797993014.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F3A4F894970FE732DE3842D744869C3FC3A81597C4CDE7B6B73329022527806)

流程说明：

1. 应用调用删除管控策略的接口，拉起健康使用设备查询本应用是否已申请权限，以及用户是否对本应用授权。
2. 若开发者没有权限或用户没有授权，则抛出相应错误码。若开发者有权限且用户已授权，则解析参数中传入的策略名称，判断策略是否存在。
3. 若策略不存在，则抛出相应错误码；若存在，则查询该策略是否正在执行。
4. 若策略在执行，则会先停止管控策略再删除。

#### 接口说明

删除策略的关键接口如下表所示：

| 接口名 | 描述 |
| --- | --- |
| [removeGuardStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#removeguardstrategy)(strategyName: string): Promise<void> | 删除管控策略。 |

#### 开发前提

删除管控策略需要申请用户授权，请先参考[请求用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-request-user-auth)章节完成用户授权。

#### 开发步骤

1. 导入相关模块。
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 调用removeGuardStrategy，删除管控策略。
  ```
  private async removeStrategy(strategyName: string): Promise<void> {
    try {
      await guardService.removeGuardStrategy(strategyName);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `removeGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
