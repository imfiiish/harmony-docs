---
title: "业务介绍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-introduction-0000002270974725
fileName: agc-help-connect-api-introduction-0000002270974725
lang: cn
section: "上架分发与运营 > Connect API > Connect API"
updated: "2026-10-28 09:18:26"
---
# 业务介绍

Connect API是一套RESTful API，通过这些API，您无需登录即可定制HarmonyOS 开发者中心提供的服务，或实现流程自动化，从而提升工作效率。

Connect API提供如下所示的各类API，供您按需调用。

在发起一个基本的Connect API调用前，您需要先获得服务端的授权，具体请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

| API类别 | 功能说明 |
| --- | --- |
| [Testing API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-guide-0000002236015562) | 您可以通过Testing API对HarmonyOS应用/元服务进行版本测试。您还可以先邀请部分测试用户进行体验，并收集用户的使用意见。 |
| [Upload Management API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-guide-0000002271160549) | 您可以通过Upload Management API完成应用的文件上传，例如APP软件包，以及应用的图标、介绍图片、视频文件等。 |
| [Publishing API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-guide-0000002271134665) | 您可以通过Publishing API完成HarmonyOS应用/元服务的发布管理工作，例如上传应用的版权版号等信息、编辑应用的简介等基本信息、更新应用视频等版本信息、提交应用发布或撤销审核等。 |
| [Provisioning API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-guide-0000002271000601) | 您可以通过Provisioning API管理证书、Profile和调试设备。 |
| [Domain Management API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-guide-0000002236041402) | 您可以通过Domain Management API管理元服务所需的业务域名和服务器域名的配置信息，例如下载、更新和查询域名信息等。 |
| [Reports API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-guide-0000002271134669) | 您可以通过Reports API查询HarmonyOS 开发者中心部分分析数据，例如下载安装、安装失败的报表数据。 |
| [Comments API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comments-api-guide-0000002770932012) | Comments API为您提供了自动化获取评论数据的能力，通过Comments API您可以获取AppGallery Connect中的评论数据，然后利用自己或者第三方（如braze）的评论分析系统作精细化分析，或者通过Comments API完成评论的回复。 |
| [PMS API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-guide-0000002778987731) | 通过PMS API，您可以实现商品和商品促销信息的创建和更新，包含商品价格，展示语言等。实现对应用内商品的价格和语言进行管理，实现全球本地化定价。 |
| [在玩服务API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-guide-0000002772518034) | “在玩”主要提供游戏的战绩工具、攻略内容等服务，您可以更新游戏中心客户端“在玩”页面的数据，例如游戏资源、玩家数据、玩家资产。 |
| [游戏道具商城API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-prop-api-guide-0000002749708536) | 游戏道具商城是直接面向玩家的游戏虚拟商品直购平台，是以黏性型商品为核心的流量阵地，是应用内购买的增强参考开发概览调用游戏道具商城API，您可以接入游戏道具商城，向玩家提供在应用外购买游戏内道具产品的服务，丰富游戏的服务形式及玩家体验。 |
| [资源包后台下载API](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-guide-0000002778987735) | 资源包后台下载是将资源文件（例如关卡包、3D角色模型、纹理等）静默下载到用户设备中，减少游戏启动后等待资源包下载的时间，解决游戏启动慢的问题，为用户提供即开即玩的游戏体验。您可以使用“API”方式在HarmonyOS 开发者中心创建并发布任务。 |

Connect API文档中会提及对**HarmonyOS应用**和**元服务**提供API能力，因为在HarmonyOS 开发者中心页面上对于**HarmonyOS应用**和**元服务**都统一归属为**应用**级别。

- 如果对HarmonyOS应用和元服务都提供的能力，则Connect API文档统一称应用，不再赘述HarmonyOS应用/元服务。
- 如果分别针对HarmonyOS应用或元服务提供的差异化能力，则Connect API文档分别体现HarmonyOS应用或元服务。
