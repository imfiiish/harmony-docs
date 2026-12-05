---
title: "查询策略运行数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-query-guard-strategy-data
fileName: screentimeguard-query-guard-strategy-data
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Screen Time Guard Kit（屏幕时间守护服务） > 守护策略管理"
updated: "2026-11-30 07:08:51"
---
# 查询策略运行数据

#### 场景介绍

从26.0.0版本开始，Screen Time Guard Kit新增支持查询管控策略运行数据，运行数据包括策略的已使用时长。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/LaB6XqCEQCSG6xtmdWQ8-Q/zh-cn_image_0000002798152942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=7963C02FE6B97A195F6D26D199EC9E17DF5C3F782434F9DE00731682D8D77648)

流程说明：

1. 应用调用查询策略运行数据的接口，拉起健康使用设备查询本应用是否已申请权限，以及用户是否对本应用授权。
2. 若开发者没有权限或用户没有授权，则抛出相应错误码。若开发者有权限且用户已授权，则解析参数中传入的策略名称，判断策略是否存在。
3. 若策略不存在，则抛出相应错误码；若存在，则查询该策略类型是否为[INCLUSIVE_DURATION_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#timestrategytype)。
4. 若策略类型不是INCLUSIVE_DURATION_TYPE，则抛出相应错误码；若策略类型是INCLUSIVE_DURATION_TYPE，则查询该策略是否正在执行。
5. 若策略未在执行中，则抛出相应错误码；若策略正在执行，查询并返回该策略下应用的使用时长。

#### 接口说明

查询策略运行数据的关键接口如下表所示：

| 接口名 | 描述 |
| --- | --- |
| [queryGuardStrategyData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#queryguardstrategydata)(strategyName: string): Promise<[GuardStrategyData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#guardstrategydata)> | 查询该管控策略的运行数据。 |

目前仅支持查询[INCLUSIVE_DURATION_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#timestrategytype)类型的策略运行数据。

#### 开发前提

查询策略运行数据需要申请用户授权，请先参考[请求用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-request-user-auth)章节完成用户授权。

#### 开发步骤

1. 导入相关模块。
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 调用queryGuardStrategyData，查询对应管控策略的运行数据。
  ```
  private async getStrategyData(strategyName: string): Promise<guardService.GuardStrategyData> {
    let usageData: guardService.GuardStrategyData = { usageDuration: 0 };
    try {
      // 查询策略类型为INCLUSIVE_DURATION_TYPE策略的已使用时长.
      usageData = await guardService.queryGuardStrategyData(strategyName);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `queryGuardStrategyData failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
    return usageData;
  }
  ```
