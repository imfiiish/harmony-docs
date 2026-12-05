---
title: "地图不显示"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-faq-1
fileName: map-faq-1
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > Map Kit常见问题"
updated: "2026-11-30 07:07:10"
---
# 地图不显示

**现象描述**

无法加载地图。

**可能原因**

1. 无网络。
2. 应用身份校验失败或地图权限未开通。
3. 未完成基本准备工作。

**处理步骤**

1. 检查是否存在日志：get network status error, code: 201, message:Permission denied。日志存在，说明应用缺少获取网络状态的权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/5FQZNttoS4qVOdrEFkqg3Q/zh-cn_image_0000002826512809.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3513438CA1417028EBA7D5323597E6B4DAAB85CE645619BCDB69A38ECCF9DA5)
  请在应用的module.json5文件中配置获取网络状态的权限。
  ```
  {
    "module" : {
      // ...
      "requestPermissions": [
        {
          "name": "ohos.permission.INTERNET",
          "usedScene": {
            "when": "always"
          }
        },
        {
          "name": "ohos.permission.GET_NETWORK_INFO",
          "usedScene": {
            "when": "always"
          }
        }
      ]
    }
  }
  ```
  请检查应用日志中是否存在日志：The network is unavailable。日志存在，说明设备网络存在问题，请检查网络状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/bw4l5B4PTualmb9vmkkI_A/zh-cn_image_0000002798152814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=192A71C77BFB47B6E31389FBDE8D5C9D2D510C0612F400B2B0F6796E27AB03F9)
2. 请检查应用日志中是否存在日志：The app does not have map permission。日志存在，说明应用身份校验失败。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/plTLIiJ3TriHcMBUIYsksw/zh-cn_image_0000002797992886.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEC84E7BB66B840316C552E7A620FB859C43907239C2B28B504AEA47B744B209)
  查看com.huawei.hms.mapservice进程日志，检查是否存在该日志：App authentication failed. code: 1002600003。参考[1002600003](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-map#section1002600003-应用身份校验失败)完成应用身份校验。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/UAbvGa8vSbSVVdX9ArBdog/zh-cn_image_0000002826632753.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=396378FA01DBCF1A1177D0B9E20FF5C569BD6D4CC3D1A323560D3068D434D07C)
3. 请参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”检查是否完成基本准备工作。
