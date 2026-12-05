---
title: "模型（Model）配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-model
fileName: ide-agent-model
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 自定义智能体配置"
updated: "2026-11-28 01:33:15"
---
# 模型（Model）配置

CodeGenie支持通过Gemini-API和OpenAI-API协议接入第三方模型，为自定义Agent提供多样化的模型选择。

从DevEco Studio 6.0.1 Beta1开始，CodeGenie支持通过OpenAI-API协议接入第三方模型。

从DevEco Studio 6.0.2 Beta1开始，CodeGenie支持通过Gemini-API协议接入第三方模型，以及新增Built-in Models内置模型。

从DevEco Studio 6.0.2 Release（6.0.2.646）开始， 支持通过服务提供商接入三方模型，URL接入时支持使用Ollama协议的三方模型。

#### 操作步骤

1. 点击界面右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/UAvgRF5KQdyvpulQjs3jeg/zh-cn_image_0000002792863202.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCB53B8F99F0EFA04FD04827A7230D1FC692164E9DF173203A9A0AD09B8E63BB)按钮，或者点击界面右上方**Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Q0GQC1VOT6mtiEbTQqX_bQ/zh-cn_image_0000002792863214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=26D6E9CDCD103178EFE35B7D6FBCCD865048E7069A69153D904DB134BBED2F25)按钮，选择**Model**，进入配置页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/HKeoA7-uS2u0LR9ejF_9gA/zh-cn_image_0000002792863208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=29DB47DAFC176C0FBC4019D55456100E0B8C23E6206C8267E451DD5D9E6A1685)
2. 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/iFCwgHv9Ski61oCuLHE_-A/zh-cn_image_0000002821743123.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F55F20E7AC309EB3D2598FE0E5D51136E5F60B2BA02113339BF604BC2713D45)按钮添加模型，当前支持通过Service Provider（服务提供商）和URL两种方式添加，推荐使用Service Provider方式。
  - 通过服务提供商添加。CodeGenie已预置主流模型服务商的配置信息，填写API Key即可快速接入。
    填写
    Name
    、
    Provider
    、
    API Key
    、
    Model
    字段后，点击
    Add
    ，校验成功后模型将被添加到列表中。
    - Name：模型名称。
    - Provider：模型的提供商，可选项包括OpenAI、Gemini、DeepSeek、Alibaba Cloud、Z.ai。
    - API Key：模型的访问密钥，在提供商网站申请。
    - Model：模型的标识。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/pDhte6_uSRyleDqOvquZfg/zh-cn_image_0000002821743115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C87878FA78B84FEE2C8B3CC38043D904570C265E9F6D0B199EEE123F26796333)
    不同Service Provider的API Key和支持的模型如下：
    | Provider | API Key获取地址 | Model示例 |
    | --- | --- | --- |
    | OpenAI | https://platform.openai.com/api-keys | gpt-5.3-codex、gpt-5.4、gpt-5.5、gpt-5.6 |
    | Gemini | https://aistudio.google.com/apikey | gemini-3-pro-preview、gemini-3-flash-preview、gemini-3-pro-image-preview |
    | DeepSeek | https://platform.deepseek.com | deepseek-v4-pro |
    | Alibaba Cloud | https://dashscope.console.aliyun.com | qwen3-coder-plus |
    | Z.ai | https://open.bigmodel.cn | glm-5 |
  - 通过URL添加。
    填写
    Name
    、
    Protocol
    、
    Url
    、
    API Key
    、
    Model
    字段后，点击
    Add
    ，校验成功后模型将被添加到列表中。
    - Name：模型名称。
    - Url：模型的访问地址。
    - Protocol：模型的协议，可选项包括OpenAI、Gemini、Ollama。
    - API Key：模型的访问密钥，在提供商网站申请。
    - Model：模型的标识。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/wnD5iL0cTmulP9ddKkZ8Gg/zh-cn_image_0000002792863206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=A44D05ED607A7BDE6E2A47884C9CA6B717C1BB53ADB05D6CBED1903DAEFAA1BE)
    配置说明、URL配置示例等内容请参考[通过URL添加模型](#section1684210554158)。
3. 在**All Models**下展示所有添加成功的模型，Built-in Models为内置模型，Custom Models为三方模型（自定义模型）。将鼠标悬浮在三方模型上会显示两个操作按钮：编辑、删除，方便开发者管理三方模型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/RY5C9sjnRueHmogQl9SKpw/zh-cn_image_0000002821743117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9364878ED4A46E6E1792C3DF02687AD1784A73497E48E4FE044B882BA829A5AF)

#### 附录

#### 通过URL添加模型

**约束与限制**

- 暂不支持开启深度思考（Deep Thinking）功能和多模态图片处理功能。

**配置说明**

- 代理配置：为了避免代理问题造成的请求超时，将内网模型服务域名添加到HTTP代理的No proxy for中。
- URL：填写URL时，若URL中包含"/chat/completions"后缀，请删除该部分，CodeGenie在请求时会自动拼接。示例如下：
  - 原URL： https://api.deepseek.com/chat/completions
  - 填写为： https://api.deepseek.com
- API Key：填写模型的访问密钥时不需要添加"Bearer"前缀。示例如下：
  - 原API Key：Bearer sk-f9e98c******8
  - 填写为：sk-f9e98c******8

**配置示例**

- 添加本地Ollama部署的模型
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/FVYqL0GxS-OAuBIrI2GBRw/zh-cn_image_0000002792863210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D78B5824624DB74DA919A81F56ABDC187E83C7E7017205BE903E16580E46F24)

- 添加DeepSeek模型（OpenAI协议）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/9ZRhzb1jSrqfg1TrU-0M4g/zh-cn_image_0000002821743121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B23602976EBC1E5E150B54B629C99369A9332BC1610563A7BBF4F31AE31E0C4)
