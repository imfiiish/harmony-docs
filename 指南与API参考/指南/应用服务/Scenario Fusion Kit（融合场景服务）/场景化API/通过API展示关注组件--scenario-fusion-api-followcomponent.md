---
title: "通过API展示关注组件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-api-followcomponent
fileName: scenario-fusion-api-followcomponent
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Scenario Fusion Kit（融合场景服务） > 场景化API"
updated: "2026-11-30 07:08:40"
---
# 通过API展示关注组件

#### 场景介绍

从6.0.1(21)版本开始，支持关注组件API功能。

Scenario Fusion Kit提供服务号关注组件功能，调用该接口可以在业务应用/元服务页面展示服务号关注组件，用户点击关注按钮可关注对应服务号。

- 用户关注服务号成功，按钮会变为已关注并置灰，在1.5秒后关注组件会自动消失。
- 用户关注服务号失败，则会出现错误提示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/tXj-HJ_VRE-DNLF-PZOPcQ/zh-cn_image_0000002798152914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=642B16430607642714AA009FA51A3296064B81038EB505BA98079BC206AA3FEA) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/LqRYdMR4RYuU7I8KyvUCKA/zh-cn_image_0000002797992986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=62673BA428FB93DA80C78C469300F4D6B04C748CC9B8D47CF337F785BB4CEEC9)

#### 前提条件

在[华为开发者联盟服务号管理首页](https://developer.huawei.com/consumer/cn/console/service/FastService/service/1063)，申请华为服务号，并获取服务号id。

1. 使用企业开发者账号登录，并完成企业认证。
2. 申请服务号并完成认证。
3. 元服务/应用须与服务号处于同一个开发者账号下。

#### 接口说明

以下是关注组件的接口说明，更多接口及使用方法请参见[atomicService（融合场景化API）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/scenario-fusion-atomicservice)。

| 接口名 | 描述 |
| --- | --- |
| [showFollowComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/scenario-fusion-atomicservice#showfollowcomponent)(ctx: [UIContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-api#uicontext), params: [FollowComponentParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/scenario-fusion-atomicservice#followcomponentparams), callback: [FollowComponentCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/scenario-fusion-atomicservice#followcomponentcallback)): Promise<void> | 调用该方法展示关注组件。 |

#### 开发步骤

1. 导入Scenario Fusion Kit模块以及相关公共模块。
  ```
  import { atomicService } from '@kit.ScenarioFusionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 在需要添加关注组件的页面，调用接口展示关注组件，示例代码如下：
  ```
  @Entry
  @Component
  struct Index {
    aboutToAppear(): void {
      // 一键关注组件。
      // pubId: 服务号ID，此处以官方小助手服务号ID为例。
      const pubId: string = '0cca1c645526449fb89d4a83e3bc25df';
      // channelId：渠道ID，长度限制32，只能是数字或字母组成; offset：设置关注组件的位置坐标。
      const params: atomicService.FollowComponentParams =
        { pubId: pubId, channelId: '', offset: { x: 0, y: 300 } };
      // 点击关注按钮的关注结果回调。
      const callbacks: atomicService.FollowComponentCallback = {
        onFollowComplete: (err, result) => {
          if (err) {
            // 错误日志处理。
            hilog.error(0x0000, 'testTag', 'Failed to get the FollowCompleteResult, error: %{public}d %{public}s', err.code, err.message);
            return;
          }
          hilog.info(0x0000, 'testTag', 'follow result: %{public}d', result.code);
          if (result.code === atomicService.FollowResult.SUCCESS) {
            hilog.info(0x0000, 'testTag', 'follow succeeded handle');
          } else {
            hilog.info(0x0000, 'testTag', 'follow failed handle');
          }
        }
      };
      // 展示关注组件。
      atomicService.showFollowComponent(this.getUIContext(), params, callbacks).catch((error: BusinessError<void>) => {
        hilog.error(0x0000, 'testTag', 'Failed to show the Follow Component, failReason: %{public}d %{public}s', error.code,
          error.message);
      });
    }
  
    build() {
      // 开发者自行实现逻辑处理
    }
  }
  ```
