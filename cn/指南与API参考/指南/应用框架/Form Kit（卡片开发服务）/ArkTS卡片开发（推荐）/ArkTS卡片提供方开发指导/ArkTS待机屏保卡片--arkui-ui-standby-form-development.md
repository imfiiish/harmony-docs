---
title: "ArkTS待机屏保卡片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui-ui-standby-form-development
fileName: arkui-ui-standby-form-development
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Form Kit（卡片开发服务） > ArkTS卡片开发（推荐） > ArkTS卡片提供方开发指导"
updated: "2026-11-30 07:11:48"
---
# ArkTS待机屏保卡片

从API version 23开始，Form Kit提供在设备待机屏保界面（即横屏充电锁屏状态下显示的界面）上显示卡片的能力，用以展示重要信息，旨在待机下也可陪伴用户。待机屏保卡片用于展示天气、日历等信息，并支持用户个性化定制。

本文介绍了待机屏保卡片的使用步骤、约束限制，并给出开发指导。

在待机屏保界面下默认为深色模式不会跟随系统。

#### 亮点/特征

- 丰富待机显示，提供个性美观的待机显示页面，打造全场景、个性化的“百变”心灵陪伴。
- 提供情感陪伴和情绪价值，在工作的时候，日程待办，提升工作效率；在学习的时候，作为时钟摆台，陪伴学习。

#### 约束和限制

1. 待机屏保卡片只支持 2*2尺寸的卡片。
2. 待机屏保卡片不推荐展示用户个人隐私敏感数据。
3. 待机屏保卡片有明确的UX设计规范。具体请参考设计指南中的待机屏保。
4. 待机屏保卡片只支持Phone中的部分机型。

#### 开启方式

待机屏保功能在系统上默认是开启的，功能开关路径“设置>桌面和个性化>待机屏保设置”，开关界面如下图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/XjymoFx-RwWGbrXZHNZBfQ/zh-cn_image_0000002797991958.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6E076C25EA77EC3867D00845956800C9E9DB6E22AAA604F04560DF666574B09)

#### 使用步骤

待机屏保支持卡片展示与卡片编辑功能（添加、移除），具体操作步骤如下：

1. 进入待机屏保界面：插入充电器或开启“不充电可显示” 开关，设备横屏锁屏并与桌面夹角45°~90°稳定摆放（折叠机需切换为外屏；同时折叠机支持帐篷模式显示），即可进入待机屏保界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/jrOUpliTRsG9Jc_uex8HmA/zh-cn_image_0000002826631827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3DB950D45BED44A64E53AA1A5936D2F5949AFF370B84C2D4C698D841225361F)
2. 进入待机屏保编辑界面：在待机屏保界面长按或双指捏合即可进入编辑界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/z2PcUbtbRxmEWOt01YxeTA/zh-cn_image_0000002826511887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4CB28696778F84541BD7C63DE6D75699ECA131FBD3259EFB57106912CFB6404)
3. 进入待机屏保卡片中心界面：在待机屏保编辑界面，上滑左侧或右侧列表至最后，点击“+”弹出卡片管理页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/q-mW386qQHOBSfJ_JkwI0g/zh-cn_image_0000002798151888.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D96298E4928A68F4DE683BBB1ABB60DBAF327B13EE7597EE07CF6DE55A931B8)
4. 进入待机屏保卡片管理页面：在待机屏保卡片中心点击“建议”会显示推荐的卡片，或者点击应用列表中的应用，弹出对应的卡片。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/EOHnhP7ySmGfA_bd4iKRPQ/zh-cn_image_0000002797991960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF4F83816BACF723CED5A48B783DA1DB5F9AD7FB21BA68B14900EC8E59EBA562)
5. 添加卡片：在待机屏保卡片管理页面，选择好卡片后，点击“添加”按钮即可添加到待机屏保界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/ylqDgfD-TGCRyh04i44Fnw/zh-cn_image_0000002826631829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=12FBBF5B9F766C69DA29E131A1A8A894854E9945F0D3C6E9B1CD4BBC9D457731)
6. 移除卡片：进入待机屏保编辑界面，点击卡片右上角的“-”即可移除卡片。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/qGqPA04-RNuoufaZfui2-g/zh-cn_image_0000002826511889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F7D9734440BDFCA77636F663EAA7BFA2A85E09E2AEDB2B35720CBB1F60AD6B5)

#### 开发准备

#### 待机屏保开放能力申请

待机屏保卡片会展示在设备的待机屏保界面，开发者需申请上架开放能力，用以保护数据隐私安全。

因此在应用调试或发布时，必须使用[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)，并在手动签名[申请Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)过程中[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)，创建应用时参考如下指导为应用接入开放能力。

1. 登录AppGallery Connect，选择“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/djTuFhm0SpSU1jPjtpv3vQ/zh-cn_image_0000002797991954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AE95CD0B517174B2C0492D85B7E8671B328A54CFA805DAD29EFE9EE8318EA87)
2. 在项目列表中找到您的项目，并点击选择需开启开放能力的应用/元服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/cvXpnC2qSCCk0IBZLWzcbg/zh-cn_image_0000002826631823.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1140A8397FCD1C2034E8173A15B1028CC6E21F135A3BF1CCE60C5CFBF35611D)
3. 在“开放能力管理”页面，点击待机屏保卡片对应的申请按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/oYavuHQlRoG8k3b-jN-K3w/zh-cn_image_0000002798151890.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=A453C128D6BBC3CCA5E7F1B43A5E68F66EB691C30D05EA4B2C985C0900A3D58C)
4. 在“新建业务申请”窗口填写申请信息，然后点击“提交”。
  申请原因：必填，包括应用介绍、使用场景、申请用途，不超过512个字符。
  上传附件：选填，提供对应卡片UI设计释义材料，仅可上传1个附件，大小不超过500MB。支持文本、表格、图片、视频、压缩包格式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/D_Gixw7NT5Gc62onBLdbUA/zh-cn_image_0000002797991962.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=636A806814D4CA5DC36ADEF5CAB4941C29F4CF1FB420F4873A18A170C1BAEA51)
5. 返回“开放能力管理”页面，原“申请”按钮变为置灰显示的“申请”，待机屏保卡片的能力开关已勾选。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/WnPl_4EZTYu4EbM3VQ8CCw/zh-cn_image_0000002826631831.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C9AA3C1A807A93E7321ECAB335AC1EA8B854276AB2DDE98EBA07DFC21742C89)
  至此，您的应用已成功开通待机屏保开放能力。

#### 开发步骤

下面给出示例，实现待机屏保卡片展示。

1. [创建卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-creation)。
2. 配置卡片在待机屏保界面展示。
  如果卡片不需要展示在待机屏保界面，配置isSupported字段为false;如果卡片已适配待机屏保卡片UX规范，配置isAdapted字段为true，系统会把卡片布局组件中backgroundImage移除；如果卡片涉及隐私敏感信息，需要配置isPrivacySensitive字段为true，用户将卡片添加到待机屏保界面则会有蒙版覆盖。具体参考[配置文件字段说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-configuration#配置文件字段说明)。

```
  // entry/src/main/resources/base/profile/form_config.json
  {
    "forms": [
      {
        "name": "widget",
        "displayName": "$string:widget_display_name",
        "description": "$string:widget_desc",
        "src": "./ets/widget/pages/WidgetCard.ets",
        "uiSyntax": "arkts",
        "isDynamic": true,
        "isDefault": true,
        "updateEnabled": false,
        "scheduledUpdateTime": "10:30",
        "renderingMode": "autoColor",
        "updateDuration": 1,
        "defaultDimension": "1*2",
        "supportDimensions": [
          "1*2",
          "2*2"
        ],
        "standby": {
          "isSupported": true,
          "isAdapted": true,
          "isPrivacySensitive": false
        }
      }
    ]
  }
```
