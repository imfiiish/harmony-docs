---
title: "业务场景设置(C/C++)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/networkboost-netmultipath-setscenedesc-c
fileName: networkboost-netmultipath-setscenedesc-c
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > Network Boost Kit（网络加速服务） > 连接迁移(多网并发)（C/C++）"
updated: "2026-11-30 07:14:23"
---
# 业务场景设置(C/C++)

从6.0.2(22)开始，支持业务场景设置。

#### 场景介绍

本节介绍如何在请求多网并发之前，通过设置业务场景来帮助系统进行多网并发管控和业务时长分析。

#### 接口说明

具体API说明详见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/network-boost-c-overview)。

| 接口名 | 描述 |
| --- | --- |
| int32_t HMS_NetworkBoost_SetSceneDesc(NetworkBoost_SceneDesc sceneDesc) | 设置业务场景。 |

#### 开发步骤

1. 导入Network Boost Kit模块。
  ```
  #include "NetworkBoostKit/network_boost.h"
  #include <cstdio>
  ```
2. CMakeLists.txt中添加以下lib，具体请见[C API开发准备](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/networkboost-preparations#c-api开发准备)。
  ```
  libnetwork_boost.so
  ```
3. 调用SetSceneDesc接口。
  ```
  int32_t SetSceneDesc()
  {
      NetworkBoost_SceneDesc sceneDesc;
      sceneDesc.duration = 0;
      sceneDesc.startTime = 0;
      sceneDesc.scene = NB_SERVICE_LOGIN;
      sceneDesc.sceneEvent = NB_SCENE_EVENT_ENTER;
      int32_t ret = HMS_NetworkBoost_SetSceneDesc(sceneDesc);
      if (ret == 0) {
          printf("业务场景设置成功: duration=%ld, startTime=%ld, scene=%d, sceneEvent=%d\n",
              sceneDesc.duration, sceneDesc.startTime, sceneDesc.scene, sceneDesc.sceneEvent);
      } else {
          printf("业务场景设置失败，错误码: %d\n", ret);
      }
      return ret;
  }
  ```
