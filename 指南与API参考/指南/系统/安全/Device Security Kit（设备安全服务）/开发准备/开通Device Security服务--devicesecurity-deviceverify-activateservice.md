---
title: "开通Device Security服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-deviceverify-activateservice
fileName: devicesecurity-deviceverify-activateservice
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Device Security Kit（设备安全服务） > 开发准备"
updated: "2026-11-30 07:14:21"
---
# 开通Device Security服务

在开通Device Security服务前，请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作，再继续进行以下开发活动。

Device Security包括应用设备状态检测、安全检测、可信应用服务、业务风险检测、数字盾服务，开发者请根据实际使用场景，选择开启某个或者多个能力开关。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)网站，选择开发与服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/v8OD7mEdQ4GS2ABuqtO0zw/zh-cn_image_0000002797992076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0149F40E84A5992E7BC4E948348F23BFF002D42C6A2CF2A821BD2151969931B)
2. 在项目列表中找到需要开通Device Security服务的项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/ZrHrr8BiQ9yleiGejCKZ9w/zh-cn_image_0000002826631945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEE1DD530B503ED4C7048D484BDAE2403512222ADB89A16746031754C31DA24A)
3. 选择“开放能力管理”Tab页，找到需要使用的功能，点击左侧的按钮，开通相应的功能。
  - **应用设备状态检测**：勾选“应用设备状态检测”并点击“保存”，接入“应用设备状态检测”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/3d2KYh1sQqipC6ED8Fn44Q/zh-cn_image_0000002826512005.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BF384452343738920A6DC05344510615646561EB1E69B25C13CA209EB6D412E)
  - **安全检测**：勾选“安全检测服务”并点击“保存”，接入“安全检测服务”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/2z1StxfhQgOvFBDBZTlgaw/zh-cn_image_0000002798152006.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=B76DF8654815F4F61EC65609616CE6970AC9C81A0FDE1574FF002E671E5CD9FE)
  - **可信应用服务**：勾选“可信应用服务”并点击“保存”，接入“可信应用服务”。
    开通“可信应用服务”需要先申请进入允许清单，请将Developer ID、公司名称、应用名称、申请使用的服务和使用该服务的场景，发送到agconnect@huawei.com。AGC运营将审核相关材料，通过后将为您配置受限开放服务使用的名单，审核周期为1-3个工作日，请耐心等待。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/3-Msp5e4RL2j4hCTjYiCHQ/zh-cn_image_0000002797992078.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=6211D64E88CDC17D2E4DEEE33DC9743FD332BDB90A6E36E1354BF8FC187115F4)
  - **业务风险检测-涉诈剧本检测**：点击“涉诈剧本检测”右侧申请按钮，接入“涉诈剧本检测”，审核通过后勾选对应服务并点击“保存”该服务配置。
    ① 在申请“涉诈剧本检测”前，需要在[华为开发者联盟](https://developer.huawei.com/consumer/cn/)网站上注册成为开发者，并完成[企业开发者实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-edrna-0000002752527889)。
    ② 点击“涉诈剧本检测”右侧申请按钮，接入“涉诈剧本检测”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/TQ9vOy7xT5imhiHFHwdTRg/zh-cn_image_0000002826631947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=93C6C324D91DD530D7F2F07D59BA02A8630D35D005C582E0A5A3DD53DC8A519B)
    ③ 参考“申请原因”中的模板，提供申请必需的相关信息，包含Developer ID、公司名称、应用名称、申请使用的服务、使用该服务的场景，然后点击“提交”按钮。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/fjTFOvDWTWqvovNtZkhZwA/zh-cn_image_0000002826512007.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=18E6EFBA52A1B0BEBF536360B4AA99355EDCE59581A3A58A0B0D4CA43BE954D5)
    提交申请后，AGC运营将审核相关材料，通过后则可保存对应的服务配置，审核周期为1-3个工作日，请耐心等待。该能力暂不支持In-house应用。
  - **数字盾服务**：申请本服务前，需于[华为开发者联盟](https://developer.huawei.com/consumer/cn/)完成[企业开发者实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-edrna-0000002752527889)。认证通过后，您将在“开放能力管理”界面中查找到相应服务入口。
    ① 点击“数字盾服务”右侧申请按钮，接入“数字盾服务”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/nfgcR11qScecK6K9qv3yNA/zh-cn_image_0000002798152008.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE6B683B5A1A9986739220097F2F79CC82F745B4B7C7BD912D322F75A8E4866A)
    请您在申请框填写“数字盾服务”申请原因和应用场景。AGC运营将审核相关材料，通过后则可保存对应的服务配置，审核周期为1-3个工作日，请耐心等待。
    ② 审核通过后勾选对应服务并点击“保存”该服务配置。
  - **星盾机密风控引擎**：在申请“星盾机密风控引擎”前，需要在[华为开发者联盟](https://developer.huawei.com/consumer/cn/)网站上注册成为开发者，并完成[企业开发者实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-edrna-0000002752527889)。
    ① 点击“星盾机密风控引擎”右侧申请按钮，接入“星盾机密风控引擎”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/rmruss3rSMSTAEYqvWsMKw/zh-cn_image_0000002797992080.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F316155761EA8A8E85D80AADD5C15A9327B9940B7C433F8255CE857AF5EEF9C)
    ② 参考“申请原因”中的模板，提供申请必需的相关信息，包含公司名称、应用用户规模、使用场景及用途，然后点击“提交”按钮。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/HM-gJHKkTeyYj1mZ8B7BTQ/zh-cn_image_0000002826631949.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E88D91D5A4416F6FF655AC4E58B63E1E7AAB0A324FB9C6F33D38C738AE642C1)
    提交申请后，AGC运营将审核相关材料，通过后则可保存对应的服务配置，审核周期为1-3个工作日，请耐心等待。该能力暂不支持In-house应用。
4. 申请Profile（.p7b）文件，具体操作请参见[申请调试Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)。
  在开通服务后，需要重新申请Profile（.p7b）文件。
