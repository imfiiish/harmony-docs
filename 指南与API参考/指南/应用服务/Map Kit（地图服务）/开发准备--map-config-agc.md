---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-config-agc
fileName: map-config-agc
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务）"
updated: "2026-11-30 07:06:39"
---
# 开发准备

请优先[开通地图服务](#开通地图服务)后，再参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作，然后再继续进行以下开发活动。

- 从HarmonyOS 5.0.2(14)版本开始，开发者无需配置公钥指纹和Client ID。
- 从DevEco Studio 6.0.0 Beta5版本开始，支持在DevEco Studio中开通地图服务。

#### 开通地图服务

Map Kit提供2种方式开通地图服务：

- 通过DevEco Studio开通地图服务。
- 通过HarmonyOS 开发者中心网站开通地图服务。

方式一：通过DevEco Studio开通地图服务

1. 登录DevEco Studio应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/XdVQdytUTvqMeIi4AJevFg/zh-cn_image_0000002797992824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=A69C2CE1659F04C63EEB5F5441397563D0BC388ABF86F52E5E00DC5AA7EFB09B)
2. 选择文件，点击项目结构。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/6UTuQXsVTNykORY8ImChfQ/zh-cn_image_0000002826632691.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A6C995E51544B80B4A172252E2B91D65A9C0FD69F8D06A8B51782804D50E754)
3. 进入“Signing Configs”页面，点击“Enable open capabilities”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/9rM74Xn0S3eZj50Yl5BarA/zh-cn_image_0000002826512749.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=996C9B5A975782A0AEB60FE8DC0B2A20BEC38BAFF6050DF6EEEA8ABBE24DAEBA)
4. 勾选“Map Kit”选项，点击“OK”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/emHVOHsXRdyn1e0yuNLBPA/zh-cn_image_0000002798152754.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=8790B3B2993A93C8C7AD35CC014C6E128FD2AB4A2F1DD5BAF8266ABC4F3F5C28)
5. 选择“Apply”应用地图服务配置，点击“OK”完成地图服务配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/wDxmPk38QpCIUh3A1Ihxwg/zh-cn_image_0000002797992826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=0990BD94E1B7A703D47964152107EBAFD930B4B215C9159EC444E2E83043F612)

方式二：通过HarmonyOS 开发者中心网站开通地图服务。

1. 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)网站，选择“应用管理”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/45bFl9JoS12llH9k20s6pw/zh-cn_image_0000002826632693.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D0FD3D5440498B9112FB1F2B1FCCAED90B21D155CA00CC4F56FD46537E08D7C)
2. 选择开放能力管理，找到“地图服务”开关，打开开关。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/z3ZiD5kBR9uxmWXYMDiXuA/zh-cn_image_0000002826512751.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=7ED2837FD84A9EF57D7CE3091EDA9D506DA93EA91D93CF456733BFEC6A2D7C80)
3. 确认已经开启“地图服务”开放能力，并完成签名。
  - 调试阶段必须申请调试证书、注册设备、开启"地图服务"后重新申请调试Profile文件，并完成手动签名。
  - 发布前请确保开通地图服务，然后请参考发布应用。
    若使用原有的Profile文件，请确保在申请Profile文件之前已开启“地图服务”。
