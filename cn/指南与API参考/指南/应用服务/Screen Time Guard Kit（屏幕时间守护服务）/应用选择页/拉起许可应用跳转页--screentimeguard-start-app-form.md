---
title: "拉起许可应用跳转页"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-start-app-form
fileName: screentimeguard-start-app-form
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Screen Time Guard Kit（屏幕时间守护服务） > 应用选择页"
updated: "2026-11-30 07:08:18"
---
# 拉起许可应用跳转页

#### 场景介绍

从6.0.2(22)版本开始，新增支持拉起许可应用跳转页功能。为实现用户在被管控期间快速跳转到许可应用的诉求，开发者可调用startAppForm接口拉起应用跳转页，页面中将展示通过接口参数传入的许可应用token对应的应用列表。用户点击其中的应用图标后能跳转到该应用。

#### 用户体验设计

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/HPOygSEpRamxNFQ7UWUoIw/zh-cn_image_0000002826512933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B5A33E9778193477C01B5F952F32A56F329CC66BC07FE03C2840DFC11787038)

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/xM2Wi8LiS3OlIObpOfpDqQ/zh-cn_image_0000002798152938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A94A0D2C4AE283F4862B2044694B8D470CCA7E5307EC9BF9AEBBED17B986DC1)

流程说明：

1. 应用调用拉起许可应用跳转页的接口，拉起健康使用设备查询开发者是否已申请权限，以及用户是否授权。
2. 若开发者没有权限或用户没有授权，则抛出相应错误码。若开发者有权限且用户已授权，将根据传入的token获取对应应用信息，同时判断是否展示TrustApp，并拉起应用列表Form。
3. 用户点击跳转页中的应用，跳转到相应的应用。

#### 接口说明

拉起许可应用跳转页的关键接口如下表所示：

| 接口名 | 描述 |
| --- | --- |
| [startAppForm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-app-picker#startappform)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), appSelection: [guardService.AppInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/screentimeguard-guardservice#appinfo), appSubTitle: string, displayTrustApp: boolean): Promise<void> | 拉起许可应用跳转页。 |

#### 开发前提

拉起许可应用跳转页需要申请用户授权，请先参考[请求用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-request-user-auth)章节完成用户授权。

#### 开发步骤

1. 导入相关模块。
  ```
  import { appPicker } from '@kit.ScreenTimeGuardKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 调用startAppForm，拉起许可应用跳转页。
  ```
  private async jumpToOtherApp(selectedAppTokens: string[], subtitle: string): Promise<void> {
    try {
      // appTokens为在许可应用跳转页中展示应用对应的token数组，可通过调用startAppPicker接口获取
      // subtitle为许可应用跳转页的子标题，可根据业务需求设置
      await appPicker.startAppForm(
        this.getUIContext().getHostContext(), { appTokens: selectedAppTokens }, subtitle, true);
    } catch(error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `startAppForm fail, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
