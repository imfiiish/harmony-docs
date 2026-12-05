---
title: "业务场景设置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/networkboost-netmultipath-setscenedesc
fileName: networkboost-netmultipath-setscenedesc
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > Network Boost Kit（网络加速服务） > 连接迁移（多网并发）"
updated: "2026-11-30 07:14:35"
---
# 业务场景设置

#### 场景介绍

应用在请求多网并发之前，通过设置业务场景，可以帮助系统进行多网并发管控和业务时长分析。

#### 接口说明

具体API说明详见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/networkboost-netboost#netboostsetscenedesc)。

| 接口名 | 描述 |
| --- | --- |
| setSceneDesc(sceneDesc : SceneDesc): void | 设置业务场景。 |

#### 开发步骤

1. 导入Network Boost Kit模块。
  ```
  import { netBoost } from '@kit.NetworkBoostKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 设置业务场景。
  ```
  try {
    let sceneDesc : netBoost.SceneDesc = {
      // scene: 'realtimeVoice' 表示实时语音业务场景，可通过业务需求配置; sceneEvent: SCENE_EVENT_ENTER 表示进入场景事件
      scene : 'realtimeVoice',
      sceneEvent : netBoost.SceneEvent.SCENE_EVENT_ENTER
    }
    netBoost.setSceneDesc(sceneDesc);
    // ...
  } catch (err) {
    console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
    // ...
  }
  ```
