---
title: "申请ACL权限和开放能力"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-minigame-acl-and-ability-0000002425276004
fileName: agc-help-release-minigame-acl-and-ability-0000002425276004
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布小游戏"
updated: "2026-10-09 13:45:28"
---
# 申请ACL权限和开放能力

- 发布小游戏必须申请JSVM权限和存储空间管理服务。
- 配置的开放能力和ACL权限信息会写入Profile，建议您在申请Profile前完成所需开放能力的配置。如果您在申请Profile后修改了开放能力配置，请重新下载Profile。

#### JSVM权限

#### 概述

JSVM权限支持小游戏开启系统JSVM的JIT权限，确保WASM格式小游戏的正常运行，并实现JS代码格式的小游戏的高性能运行，提升玩家的游戏体验。

#### 申请JSVM权限

1. 登录HarmonyOS 开发者中心，进入开发者管理页面。
2. 在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“HarmonyOS”。在APP ID列表中找到并点击选择您需要申请权限的小游戏。
3. 选择“ACL权限”页签，搜索“ohos.permission.kernel.ALLOW_EXECUTABLE_FORT_MEMORY”并申请该权限，申请方式请参照申请ACL权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/UkavXOC5SQ2JUztsQoAjpw/zh-cn_image_0000002748610341.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=88490291D70E5F21613775FC4866B4C2431C28E4DF327DAA512F0EE656AF958D)
4. 权限申请通过后，请前往“ID、证书和Profile > Profile”页面点击“添加”，申请包含JSVM权限的Profile，申请方式请参考申请发布Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/YlbS9TckTg6JUhRL4lMadw/zh-cn_image_0000002718930446.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=113D0087C275B31CF80B87B1A6649757ED8C5C838A2E6392F1A5A7D629C9BC95)

#### 存储空间管理服务

如果您在[创建小游戏](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-minigame-0000002434138360)时已申请存储空间管理服务，可跳过此章节。

#### 概述

存储空间管理服务支持小游戏申请差异化的存储空间大小，帮助游戏存储更多的缓存数据。

#### 申请存储空间管理服务

1. 登录HarmonyOS 开发者中心，进入开发者管理页面。
2. 在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“HarmonyOS”。在APP ID列表中找到并点击选择您需要申请权限的小游戏。
3. 选择“开放能力管理”页签，开始为小游戏申请存储空间管理服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/4ZPKOmq7RWe3Mgjw59dwxw/zh-cn_image_0000002719090364.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B31588E137FA1D67899C4258E5818362703E4ECDCFDEC56989F429F69DFA386)
4. 搜索“存储空间管理”，点击对应能力后面的“申请”，打开“新建业务申请”窗口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/VwkaexMfTpm1w8CGuC_Mww/zh-cn_image_0000002748530265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEE4C4D5864B8CC28598BA9250C513FB81720737CAB6F664D949CC6763EF2681)
5. 在“新建业务申请”窗口填写申请信息，然后点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/YxSAcyrsTCCH3ousqOZ-IQ/zh-cn_image_0000002748610349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE61162603AE461F4AEAED5D51A76B303AEAD5CEDC3CA543406C17FFE43DB7B2)
  | 配置项 | 必填/选填 | 说明 |
  | --- | --- | --- |
  | 存储空间 | 必填 | 请选择所需的存储空间大小。可选择大小为512MB、1GB、1.5GB和2GB，默认选择512MB。 |
  | 申请原因 | 必填 | 申请存储空间管理的原因，请按照模板填写相关信息，字数不超过512个字符。 |
  | 上传附件 | 选填 | 仅可上传1个附件，大小不超过500MB。支持文本、表格、图片、视频、压缩包格式。 |
  大部分游戏当前推荐申请1GB的存储空间。如果您需要申请更大的存储空间，请提供合理的申请原因，运营将会对您提供的申请原因进行严格的审核。
6. 提交申请后打开互动中心页面，可看到申请已提交的消息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/2WkOUsytQmGxYvMK36TjYw/zh-cn_image_0000002718930444.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACF2D7012A8CE2D6502FDAF1E02973AE7A41EBF2C4D70F430C4D7D6EA6150BA5)
  返回“开放能力管理”页面，存储空间管理显示“申请中”，1-3个工作日反馈申请结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/UQ7A92OrTwWhXgq6GPZV4A/zh-cn_image_0000002748610347.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=815E203A5CF423C75B043EC168B94C615DBA09A830AD15870CC785B07D2D54AD)
7. 申请审批通过后，互动中心将会发送通知给您，同时存储空间管理的能力开关会为您自动开启。如需更改存储空间大小，请点击“申请”重新提交申请。
  存储空间管理能力不可关闭。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/HY3IpDoWQ9uGlQC3mVxtrg/zh-cn_image_0000002748610339.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D029FB42E7F683D6FB6DE80E8AD1CE59774C8A8CE16592031EEAF636D25AC07)
8. 能力申请通过后，请前往“ID、证书和Profile > Profile”页面点击“添加”，申请包含存储空间管理能力的Profile，申请方式请参考申请发布Profile。
