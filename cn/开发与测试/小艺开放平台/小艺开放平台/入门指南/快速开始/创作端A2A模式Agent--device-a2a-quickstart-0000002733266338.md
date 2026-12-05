---
title: "创作端A2A模式Agent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/device-a2a-quickstart-0000002733266338
fileName: device-a2a-quickstart-0000002733266338
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 入门指南 > 快速开始"
updated: "2026-11-23 08:20:11"
---
# 创作端A2A模式Agent

#### 何时创建

端侧Agent是指部署在用户设备本地运行的Agent，能够充分利用你HarmonyOS APP内的能力，让用户在小艺内使用你的Agent时，尽可能的复用端侧应用内Agent的体验。

✅推荐场景：

你已经有成熟的端侧应用Agent，希望将自己的Agent通过小艺APP为用户提供服务，获得系统级入口能力。

#### 创建步骤

端A2A模式Agent的接入分为两大块：APP端实现和平台配置。

#### 第一步：APP端实现

**前置条件**

- 已开发HarmonyOS APP并在HarmonyOS开发者中心发布。
- APP已有可呈现给用户对话使用的Agent。
- DevecoStudio支持AgentExtensionAbility（API版本24和26.0.0创建方式不一致，详情见下文）。
- 端A2A在手机侧运行和测试，手机设备也要满足支持API24及以上版本。

**APP端的A2A接入准备**

APP端只需增加一层接入适配，不需要重写已有Agent。接入由三个文件共同完成：AgentExtensionAbility、module.json5和agent_config.json。

**创建AgentExtensionAbility**

1. （API版本24以上）在entry目录，右键选择“New > ArkTS File”，新建一个文件并命名为AgentExtAbility.ets，并且在Module中的module.json5中注册AgentExtensionAbility。
2. （API版本为26.0.0及以上）可参考应用内Agent开发接入。

**在module.json5中注册**

```
{
  "name": "AppAgentAbility",
  "srcEntry": "./ets/agentextability/AppAgentAbility.ets",
  "type": "agent",
  "exported": true,
  "metadata": [{
    "name": "ohos.extension.agent",
    "resource": "$profile:agent_config"
  }]
 }
```

这里的name是真实Ability名称，稍后要如实填写到AgentCard和小艺开放平台的“**应用服务名称**”，**若不如实填写则无法进行通信**。

**创建AgentCard**

在resources/base/profile/agent_config.json中描述Agent，具体可参考[AgentCard定义规范](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/agentcard-0000002765284425)。

```
{
  "module": {
    "name": "entry",
    "type": "entry",
    "description": "$string:module_desc",
    "mainElement": "EntryAbility",
    "deviceTypes": [
      "default"
    ],
    "deliveryWithInstall": true,
    "installationFree": false,
    "pages": "$profile:main_pages",
    "abilities": [
      {
        "name": "EntryAbility",
        "srcEntry": "./ets/entryability/EntryAbility.ets",
        "description": "$string:EntryAbility_desc",
        "icon": "$media:layered_image",
        "label": "$string:EntryAbility_label",
        "startWindowIcon": "$media:icon",
        "startWindowBackground": "$color:start_window_background",
        "exported": true,
        "skills": [
          {
            "entities": [
              "entity.system.home"
            ],
            "actions": [
              "ohos.want.action.home"
            ]
          }
        ]
      }
    ],
    "extensionAbilities": [
      {
        "name": "AgentExtAbility",
        "icon": "$media:icon",
        "description": "agent",
        "type": "agent",
        "exported": true,
        "srcEntry": "./ets/agentextability/AgentExtAbility.ets",
        "metadata": [
          {
            "name": "ohos.extension.agent",
            "resource": "$profile:agent_config",
          }
        ]
      }
    ]
  }
}
```

#### 第二步：平台配置

**在小艺开放平台创建端A2A**

按照如下顺序完成模式选择、应用关联、AgentCard导入、保存和真机发布。

**新建Agent并选择“端A2A模式”**

进入“新建项目→Agent”，选择与APP部署方式匹配的开发模式。HarmonyOS应用接入选择“端A2A模式”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/l6fdCnvKR6-OjqPPqjxllQ/zh-cn_image_0000002746745526.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=F91C59D039DAAB0A0C72AAF3AF69DC2BD774FE79F9D32A962D59C1D9E9E964D5)

**关联HarmonyOS应用**

在“应用信息”步骤点击“选择应用”，从当前开发者账号下可用的HarmonyOS应用中选择目标APP。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/RV4YijjKTsSKeo580ZuX-w/zh-cn_image_0000002776956512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=973B807212EE90D59381D8DC40C6D6F464DCA3A06EA6A355DE610C6BDB264ED5)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/IkquKIFGRi2Wr5mEjhtxgw/zh-cn_image_0000002746746382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=03F1B11E0FCBCE531026B471F13F176F583187B385E77E50ED88D61DB5226223)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/yVkEQOqXQHGYtk0JgYl6jA/zh-cn_image_0000002746907826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E62A6D15AD6772278F70420269A9BED0F300A94189942EF03BD9B0FFF1CCD27)

**填写应用服务名称**

平台需要“应用服务名称”来定位APP内的AgentExtensionAbility。**要准确填写module.json5中type=agent那一项的name，否则无法进行通信**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Cu2QCBjzSs6hNUdaCgfZYQ/zh-cn_image_0000002776346999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F39CE08636614A232DFDDCAEDBAC0F444B45CB8882C974ED657EED8975E5892)

**导入AgentCard并创建Agent**

创建Agent时，在AgentCard步骤点击“手动导入”，上传APP工程中的agent_config.json。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/0gubQlErTI2krq4tXcW9jg/zh-cn_image_0000002776347017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBAC6FDF951DDA3132620C5507D4AE147D608308024AB603310EECBECC3E4601)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/a7kMHjDITCmbti8uDBPEXg/zh-cn_image_0000002746908102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C73D5E036B4078162D847ADC5CA1741103F562FAE327637382B773645806790)

文件解析完成后，在“选择Agent”下拉框中选择要接入的Agent，再点击“确认创建”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/9Z8eOp1HRNCwRlDrlrhJoQ/zh-cn_image_0000002746908528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=B023FA426A929DE44A5A61DD4C5930FCB5C396AEB24E5F6516059E44879FDCBA)

**创建后核对基础信息**

创建完成后进入“配置→基础信息”，核对关联应用、包名、服务名称和AgentCard信息。这里的按钮用于“重新选择”应用或“重新导入”AgentCard。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/lbsAy63jTN6JgjS78L81kA/zh-cn_image_0000002772814523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E8CC2C7F37D812748A28F688F7BB0D4D137FD681481E7AEF480645FDD148053)

**按需配置端插件权限**

如果Agent需要使用位置、文件、电话、闹钟、联系人或图库等端侧能力，在“配置→端插件权限”中添加对应权限。如无需要可不进行配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/TrnyRshuSI-pgvRvtL1Feg/zh-cn_image_0000002743138484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F98EF71C05C61C4FE1A542FC168AE3036C9F2ABA25069E1E973553750C911E4)

**完成可选的对话体验配置**

“编排”页还提供快捷指令、背景图片和角色声音等配置。它们用于完善体验，不是端A2A最小链路的必填项。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/gK84sBmtSeqJZ4IhICqSsQ/zh-cn_image_0000002812553091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CDAF83B4A7E3B18F4454129E7E1221CD3267B99EDA9BA872EF69F66FD009955)

- 快捷指令适合配置用户高频使用的功能。
- 背景图和角色声音仅作用于用户体验层面，对A2A是否连通不产生任何影响。

**保存并发布真机测试**

完成配置后先点击页面右上角“保存”，通过点击“真机测试”按钮进行真机测试。端Agent模式不支持云侧调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/f7-rVs-XTcOgRI3ITtKYiw/zh-cn_image_0000002783236434.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4C105E942D0F2A24F9BC03FD501F4505AD9A67ED6210C707F0260AF14DAFFD6)

**配置真机测试用户组**

在Agent左侧进入“测试白名单”，创建或启用真机测试用户组，并确认当前华为账号已加入用户组。发布真机测试时选择需要生效的用户组。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/6-5QMjJ7Tuy4GmCECjdSaw/zh-cn_image_0000002743141220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=78BC40BEBB600E0090D8A61945BD3D987662DDA369E8EBAD678B7325D5F8621E)

**发起第一次对话**

在测试真机的小艺对话列表中找到刚发布的Agent，真机测试的Agent会带有“开发中”的标志，第一次可只验证一问一答。确保小艺和APP消息已经互通，若消息无法互通，请检查消息是否按照[A2A协议](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/hmaf-a2a-protocol#导入模块)定义规范。如小艺APP中未检测到最新版本的Agent，请重启小艺APP以刷新进程，待Agent数据同步完成后，再行使用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/VnDShZcdTiW1DyHRV-t05w/zh-cn_image_0000002806912709.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A067BBE32DB6A58D343EA0EF6AD9421A2E8F418D4DBB4E4A24F1A386A4975E3)

**错误调试，如果对话中信息无响应，同时查看DevEcoStudioHiLog**

手机端不显示详细接入错误，可能对话发出后无任何响应，因此对话失败时，请同时打开DevEcoStudio的Log/HiLog，选择测试真机和APP进程，并按接入层TAG过滤。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/qDzg_yIQR6SZ21Xvg8ht1Q/zh-cn_image_0000002735787042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8B01D6008DC27D1832B03C52A61F119738713FBB8276D2577A0597AFB94D32A)

正常情况下能够看到onConnect、onAuth、onData和sendData success。出现onData说明消息已经进入APP；出现sendData success说明APP已经回包。

如果对话正常，则会显示开发者预设的信息，祝贺你，端A2A接入成功，如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/70l3PQsIRxGE2uJ8Rly8ag/zh-cn_image_0000002746749572.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=C13C499E8643DB91E02254B45628A7B7B3043B117D255AC45D36D02E413881C4)

**接入完成检查**

- APP已有Agent能独立处理文本并返回结果。
- AgentExtensionAbility已创建并在module.json5注册。
- AgentCard的Bundle、Module、Ability映射与工程一致。
- 最新HAP已安装到测试真机。
- 平台已关联正确APP，并填写真实应用服务名称。
- 创建Agent时已导入AgentCard，配置已保存。
- 真机测试版本已发布，当前账号在有效测试用户组内。
- HiLog能看到onData和sendData success。
- 小艺能显示APP Agent的真实回答。
