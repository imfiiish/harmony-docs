---
title: "外设驱动访问权限"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/driverextensin-permission-request
fileName: driverextensin-permission-request
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > 扩展外设基础驱动开发"
updated: "2026-11-30 07:14:28"
---
# 外设驱动访问权限

扩展外设模块可通过绑定设备和驱动实现交互能力。出于安全管控要求，系统设备绑定驱动程序已实施权限保护机制。开发者在调用相关接口前，需提前申请“外设驱动访问权限”的能力开关。申请通过后，才能使用该能力。

#### 配置流程

- 登录[HarmonyOs开发者中心](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/)，选择“开发与服务”。
- 选择开发者管理ID、证书和Profile->APP ID->开放能力管理，点击选择应用下拉框，配置对应的应用，在下方搜索栏搜索输入外设驱动访问权限，最后点击“外设驱动访问权限”对应的“申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/aX-8TjdmRKeFUtaWb73eWA/zh-cn_image_0000002798152124.png?HW-CC-KV=V1&HW-CC-Date=20261205T121156Z&HW-CC-Expire=31536000000&HW-CC-Sign=095EAD66631F5B620041347BCA0829D251D225BEC8C3538FDB6315CE40322024)
- 参考“申请原因”中的模板，提供申请必需的相关信息，包括应用介绍、使用场景、申请用途，然后点击“提交”按钮。（ 注：若当前应用申请驱动权限，无需填写AppId。）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/vBsZCQDsQyuD0RPIsaKSSg/zh-cn_image_0000002797992198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121156Z&HW-CC-Expire=31536000000&HW-CC-Sign=541BFB528F2E69EF613CCA8C504CC1FDDB3BC7204BD34F0579436533A2BE2EA0)
- 返回“开放能力管理”页面，申请状态变为“申请中”，1~3个工作日内反馈申请结果，请留意互动中心的“服务开通申请”信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/X5EXEBIqQXmRnFse8Hz3bQ/zh-cn_image_0000002826632065.png?HW-CC-KV=V1&HW-CC-Date=20261205T121156Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2C130164126667675AFD99DCC8F1195EFC3ADC28A50C5D3994C0780FF37C916)
- 申请通过后，申请状态从“申请中”会变为“已通过”，至此，应用已成功获取外设驱动访问权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/EDGL-UhhRTKIKt2bLqwp1A/zh-cn_image_0000002826512125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121156Z&HW-CC-Expire=31536000000&HW-CC-Sign=D15662E536793F4EF8E7D9A5802431A5EBE300BAAD25F520AC727B9E491AD47D)

#### 权限申请限制

- 仅支持企业开发者申请，仅支持应用使用，不支持元服务。
- 绑定同AppId的驱动应用时无需填写AppId，绑定非自身驱动应用需填写AppId。
