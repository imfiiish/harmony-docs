---
title: "HarmonyOS 开发者中心准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-agc-works-0000002342950440
fileName: games-binary-optimization-agc-works-0000002342950440
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 二进制优化服务 > 准备工作"
updated: "2026-11-12 01:26:18"
---
# HarmonyOS 开发者中心准备

#### 注册开发者账号

若您还没有实名认证的华为开发者账号，请前往华为开发者联盟网站注册开发者账号并完成实名认证，详细操作请参见[账号注册认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-0000002723008096)。

#### 创建项目和应用

若尚未在HarmonyOS 开发者中心创建项目和应用，请参考[创建项目](https://developer.huawei.com/consumer/cn/doc/app/agc-help-createproject-0000001100334664)和[创建应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。

- “支持设备”选择“手机”。
- “应用分类”选择“游戏”。

#### 创建API客户端凭证

API客户端凭证是HarmonyOS 开发者中心用于管理用户访问AppGallery Connect API的身份凭据，您可以给不同角色创建不同的API客户端凭证，使不同角色可以访问对应权限的AppGallery Connect API。在访问某个API前，必须创建有权访问该API的API客户端凭证。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面，在左侧导航栏选择“ID、证书和Profile > 凭证”，在右侧页面选择“开发者级凭证”，在“API客户端凭证”卡片内点击“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/-oQBlalPRb-HDSK_fqlt0A/zh-cn_image_0000002498712181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=29760F5D8BB3F683E14960E067225161DF2DCA4452448708203625D676F28308)
2. 在“创建API客户端凭证”页面中填写信息后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/qzpP-DhWSumt4qsrCUgfUg/zh-cn_image_0000002408498677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=F41DEF0D76BD3DB93F1ED047275AC937ADACE13C5A6AC14B994154C68D38F4B1)
3. API客户端凭证成功创建后，请记录下客户端ID和密钥，作为获取Token的请求参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/7j793pH9Sle_o28tNFdIFg/zh-cn_image_0000002408418565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=70F37FAE8DDC3482C7BCF529C1BF1662A4A94B7F2156716D9DA9F134EBC40BF6)
