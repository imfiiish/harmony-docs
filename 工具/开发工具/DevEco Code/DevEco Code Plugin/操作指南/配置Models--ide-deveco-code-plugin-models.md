---
title: "配置Models"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-plugin-models
fileName: ide-deveco-code-plugin-models
lang: cn
section: "工具 > 开发工具 > DevEco Code > DevEco Code Plugin > 操作指南"
updated: "2026-11-28 01:36:25"
---
# 配置Models

DevEco Code支持通过服务提供商添加和手动添加第三方模型，为自定义Agent提供多样化的模型选择。

#### 操作步骤

1. 可通过如下三种方式进入配置页面：
  - 点击菜单栏File > Settings > AI > Models（鸿蒙电脑版DevEco Code为**File > Settings > Extensions > AI > Deveco Code Setting** **> Models**）。
  - 点击DevEco Code界面的Menu中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/PESF2J8oTH234YNPg8Vu-A/zh-cn_image_0000002793023270.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D2210F43F3BD49F75BC0A7FE94642F5B8309BC118B4A335A6BDD81447595E0F)Models卡片。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/rlgGfJ8CS5qfKNGc8LazKw/zh-cn_image_0000002821823215.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D5007849AB94C08724D1A89B841CB26C6CEFF6D138A1D45628632A92112C601)
  - 在输入框的模型下拉框中点击Add model。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/CiSduh3HSeSA5oAZ4flplQ/zh-cn_image_0000002792863308.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A6A59AD552B286336CB4DC886DC8E0331B2E9A9247D8FD89764D5DB89CC3E07)
2. 进入配置页面后，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/7-T9OveQRGqhR1aOd_NVFw/zh-cn_image_0000002821823217.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BDB25571ECFC8E6D41DE9EA59FD2F819366C69C9C3CBDE250E7D03D34D176B2)/**Add Model**添加模型，支持通过服务提供商添加和手动添加。
  - 通过服务提供商添加。DevEco Code已预置主流模型服务提供商的配置信息，选择服务提供商，填写对应API Key，选择要对接的模型，点击Confirm即可快速接入。
    - Provider：必填，服务提供商名称。
    - API Key：必填，模型的访问密钥，在服务提供商网站申请。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/8pkDMkFkQ0-0ZlxByTY5iw/zh-cn_image_0000002821823213.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=733702C2EB33BBEDD69F78CCFDFD040698C4CE66190D0429955CDE00A85C02B2)
  - 手动添加。填写Provider Name、URL、Protocol、API Key、model-id、model-name后，点击Confirm，模型将被添加到列表中。同时，点击Add Model可添加多个model-id和model-name。
    - Provider Name：必填，服务提供商名称。
    - URL：必填，模型的访问地址。
    - Protocol：必填，模型的协议，协议类型包括：OpenAI Compatible、OpenAI、Anthropic。
    - API Key：选填，模型的访问密钥，在提供商网站申请。
    - model-id：必填，模型ID。
    - model-name：选填，模型名称。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/NRRcw9W5S7qeJ2Ib-TDspQ/zh-cn_image_0000002793023266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=369D2633D728B5BA393058552EF1F9BE7646A2D4E53F512BDBE94699E59C371E)
3. 在模型设置页展示添加成功的所有服务提供商和模型，服务提供商名称为DevEco Code的模型列表是内置模型，当前内置模型为GLM-5.1和GLM-5.3。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/e6JQxbv6Sc-QUi7lgQPhag/zh-cn_image_0000002793023268.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=9234A5DCE58B8696FA4B76E75CA1C4A913E89697DD30922806CB29454998946B)
4. 对添加的模型进行编辑或删除。
  - 对于通过服务商添加的模型，将鼠标悬浮或者点击服务提供商时，会显示删除按钮。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/CS9ndNXwTtOLrq2ie3oiJg/zh-cn_image_0000002792863296.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE8C49324ACC86FBEEDF8266ECD76231DCA1CEE50B67501EDDC32BF47EEBDB87)
    同时，点击**Add model**进入配置界面后，支持通过**Reset**重置API Key，方便开发者管理。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/ESrY0VwwT1edWiYGLbXA8w/zh-cn_image_0000002793023264.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8AFDD4E7931BCFED19F11F72C077799106030D80F81AB96D84DF1F7DA8F5C7B)
  - 对于手动添加的模型，将鼠标悬浮或者点击服务提供商和模型时，会显示编辑、删除操作按钮，支持编辑或删除服务提供商和模型，方便开发者管理。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/xKPpj-TIS5Ot1NsAWyJrVw/zh-cn_image_0000002792863298.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=20606FC3A30126A51FF9324E50ECAC75060BA108066C01572EEE5C61A92EDEFE)
5. 添加完成后返回DevEco Code，在输入框的模型下拉框中选择已配置的模型，进行问答。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Y0kGOE-aRZqZtJiQjWhCeQ/zh-cn_image_0000002821823211.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2F1CCB5BB1DECC56AE9E133A84207DE9EA35CF270669249C2ECDEB99DF6A2E9)
