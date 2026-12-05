---
title: "添加策略"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-add-guard-strategy
fileName: screentimeguard-add-guard-strategy
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Screen Time Guard Kit（屏幕时间守护服务） > 守护策略管理"
updated: "2026-11-30 07:07:43"
---
# 添加策略

#### 场景介绍

当管控应用希望创建新的屏幕时间守护规则时，可以调用添加管控策略的接口。根据参数中传入的策略设置指定应用的停用时间。一旦策略被创建并启用，系统将根据策略规则对用户的屏幕使用行为进行管控。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/7X1PDIFQREagt96gONCl5w/zh-cn_image_0000002797993010.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=028A770E3538C8E13AA6E981E9DFA5161ADE517A91A522D96D1961F89B22058E)

流程说明：

1. 应用调用添加管控策略的接口，拉起健康使用设备查询本应用是否已申请权限，以及用户是否已给本应用授权。
2. 若开发者没有权限或用户没有授权，则抛出相应错误码。若开发者有权限且用户已授权，则解析参数中传入的策略，判断策略是否有效、是否重复、数量是否超限。
3. 若策略正常，则记录到本地数据库；否则，抛出相应错误码。

1. 可设置时间策略类型[TimeStrategyType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#timestrategytype)：起止时间策略表示策略在一天内配置的起始时间和结束时间内生效；总时长策略表示一天内策略生效的总时长；共享时长策略表示策略关联的所有应用共享同一可用时长配额。
2. 可设置限制类型[RestrictionType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#restrictiontype)：按许可清单限制时，管控传入应用之外的应用；按禁止清单限制时，管控传入的应用。
3. 可设置一周内重复执行时间[TimeStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#timestrategy)：支持填写1~7的number数组，表示策略在周一到周日的某些天重复执行；若不设置，则策略只执行一次。

#### 接口说明

添加策略的关键接口如下表所示：

| 接口名 | 描述 |
| --- | --- |
| [addGuardStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#addguardstrategy)(guardStrategy: [GuardStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#guardstrategy)): Promise<void> | 添加屏幕时间管控策略。 |

#### 开发前提

添加管控策略需要申请用户授权，请先参考[请求用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-request-user-auth)章节完成用户授权。

#### 开发步骤

1. 导入相关模块。
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 定义屏幕时间管理策略。
  ```
  private guardStrategy: guardService.GuardStrategy = {
    name: 'GuardStrategy', // 策略名称，由开发者自定义
    timeStrategy: {
      type: guardService.TimeStrategyType.START_END_TIME_TYPE, // 时间策略类型，此处为起止时间策略
      startTime: '19:00', // 管控起始时间，此处表示管控于19点开始
      endTime: '21:00', // 管控结束时间，此处表示管控于21点结束
      repeat: [1, 2, 3, 4, 5, 6, 7] // 重复执行时间，此处表示管控在周一至周日均生效
    },
    appInfo: { appTokens: [] }, // 应用token，可通过startAppPicker接口获取
    appRestrictionType: guardService.RestrictionType.BLOCKLIST_TYPE // 限制类型，此处为禁止清单类型，表示对appInfo指定的应用进行管控
  };
  ```
3. 调用addGuardStrategy，添加屏幕时间管控策略。
  ```
  private async addStrategy(guardStrategy: guardService.GuardStrategy): Promise<void> {
    try {
      await guardService.addGuardStrategy(guardStrategy);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `addGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
