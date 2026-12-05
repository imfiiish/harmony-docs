---
title: "拉起应用选择页"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-start-app-picker
fileName: screentimeguard-start-app-picker
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Screen Time Guard Kit（屏幕时间守护服务） > 应用选择页"
updated: "2026-11-30 07:07:43"
---
# 拉起应用选择页

#### 场景介绍

在需要为指定应用设置管控规则的场景下，管控应用通过调用拉起应用选择页的接口拉起选择页后，使得用户能够选择目标应用。在用户选择完毕并点击完成按钮后，接口会返回选中应用的token。管控应用获取到目标应用的token后，可以根据token为选定应用设置管控规则。

#### 用户体验设计

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/1fr9pQB9RV25njU3R-8CdA/zh-cn_image_0000002797993008.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E8BBE18DFA42A6A8D1D6F20D5629AFB2CECA389AF1462560517670E5C8560A2)

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/QEEvfIy1Tt-L7NvISJm-kA/zh-cn_image_0000002826632875.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB9DB862A0949F9867A16E6E279256BE38396D5755B5CA34150F509DAAFE11ED)

流程说明：

1. 应用调用拉起应用选择页的接口，拉起健康使用设备查询开发者是否已申请权限，以及用户是否授权。
2. 若开发者没有权限或用户没有授权，则抛出相应错误码。若开发者有权限且用户已授权，应用将拉起应用选择列表，并根据传入应用token信息预勾选对应应用。
3. 应用选择页将用户选中的应用列表转化为token列表返回给调用接口的应用。

#### 接口说明

拉起应用选择页关键接口如下表所示：

| 接口名 | 描述 |
| --- | --- |
| [startAppPicker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-app-picker#startapppicker)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), appSelection: [guardService.AppInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#appinfo)): Promise<string[]> | 拉起应用选择页。 |

1. 为保证系统基础功能正常，电话、时钟、联系人、设置、未成年人模式等不会出现在应用选择列表中。
2. 为确保管控逻辑清晰，管控发起应用本身和已授权的管控应用不会出现在应用选择列表中。

#### 开发前提

拉起应用选择页需要申请用户授权，请先参考[请求用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-request-user-auth)章节完成用户授权。

#### 开发步骤

1. 导入相关模块。
  ```
  import { appPicker } from '@kit.ScreenTimeGuardKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 调用startAppPicker，拉起应用选择页。
  ```
  private async getAppTokens(selectedAppTokens: string[]): Promise<string[]> {
    try {
      let newSelectedAppTokens: string[] =
        await appPicker.startAppPicker(this.getUIContext().getHostContext(), { appTokens: selectedAppTokens });
      return newSelectedAppTokens;
    } catch(error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `startAppPicker fail, errCode is ${err.code}, errMessage is ${err.message}`);
      return selectedAppTokens;
    }
  }
  ```
