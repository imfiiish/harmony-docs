---
title: "能力扩展：AgentUIExtensionAbility"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/expansion-a2a-device-0000002774488256
fileName: expansion-a2a-device-0000002774488256
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 端A2A模式Agent"
updated: "2026-11-02 09:08:59"
---
# 能力扩展：AgentUIExtensionAbility

通过上述文档我们已经完成端侧Agnet开发和端侧A2A真机测试的“AI 冰箱管家”实践案例，现在重点介绍AgentUIExtensionAbility的作用、开发流程、端A2A关联方式及真机调测方法。

**AgentUIExtensionAbility能力介绍**

AgentUIExtensionAbility是HarmonyOS提供的带界面Agent扩展能力，可用于承载Agent的原生ArkUI交互界面。

开发者可以在现有端侧Agent基础上，通过AgentUIExtensionAbility为Agent增加可视化交互能力，使用户在与小艺交互过程中，能够查看应用业务数据，并通过图形界面完成操作。相比仅通过文字返回执行结果，带界面的Agent能够提供更丰富的信息展示与交互体验。

**主要能力包括：**

- 原生界面展示：通过ArkUI实现与应用业务相关的可视化界面。
- 业务数据展示：展示Agent查询到的应用数据，例如食材库存、临期食材及推荐食谱。
- 界面交互操作：支持通过按钮、列表等组件触发应用业务操作。
- 端Agent协同：结合已有AgentExtensionAbility，实现任务执行结果与UI展示的协同。

以“AI 冰箱管家”为例，用户向小艺发出“查看我的冰箱”指令后，可在支持的交互容器中展示冰箱库存界面，包括食材名称、数量、储存位置、购买日期、到期日期等信息。

**实现原理：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/HMk4hvXqSyKXrM5EsEJ32Q/zh-cn_image_0000002803808379.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DBF7F1BB4BC712FEAD4FEE8DA56DB4FE883B67FBA17BDF5FE6CDECEA86F5035)

| **模块** | **主要职责** |
| --- | --- |
| AgentExtensionAbility | 接收小艺端 A2A 请求、识别意图、调用业务工具、返回任务结果 |
| AgentUIExtensionAbility | 提供智能体 UI 扩展入口，管理智能体 UI 扩展的生命周期及界面会话 |
| ArkUI 页面 | 开发者自定义的 ArkUI 页面，负责数据展示和界面交互 |
| 业务服务层 | 执行食材查询、更新、删除、食谱推荐等操作 |
| 本地数据库 | 持久化存储应用业务数据 |

ArkUI页面文件由开发者自行实现，例如本案例中的FridgeAgentUI.ets，属于自定义页面文件名，并非我们官方提供的固定组件。

#### **开发准备**

在开始开发前，应具备以下环境和条件：

| **准备项** | **要求** |
| --- | --- |
| 开发工具 | DevEco Studio |
| 开发语言 | ArkTS |
| UI 框架 | ArkUI |
| HarmonyOS SDK | 使用包含 [A2A (A2A协议)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/hmaf-a2a-protocol)、AgentUIExtensionAbility 的适配版本（API version 26及以上） |
| 现有应用 | 已实现基本业务功能的HarmonyOS应用 |
| 端 Agent | 已通过AgentExtensionAbility实现端A2A接入 |
| 测试设备 | 支持对应Agent UI能力的HarmonyOS真机 |

#### **SDK支持情况**

在DevEco Studio中检查项目使用的SDK版本，支持A2A (A2A协议)、AgentUIExtensionAbility（API version 26及以上）。

#### **检查现有端侧Agent**

**确认现有工程已经具备：**

1. AgentExtensionAbility扩展入口。

2. 正常运行的端A2A请求处理逻辑。

3. 已注册的扩展组件配置。

4. 可被Agent调用的业务服务。

5. 已完成的小艺开放平台基础关联。

#### **创建AgentUIExtensionAbility扩展组件**

#### **AgentUIExtensionAbility生命周期与页面加载**

为了理解Agent UI的运行机制，需要先了解HarmonyOS UI扩展组件的生命周期。

华为官方[AgentUIExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-agent-agentuiextensionability)、[UIExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiextensionability)、[UIExtensionContentSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession)文档提供了UI扩展组件加载ArkUI页面的方法。

其中，onSessionCreate() 用于接收UI会话对象，loadContent() 用于将指定ArkUI页面加载到UI扩展窗口。

#### **接入AgentUIExtensionAbility组件**

在现有HarmonyOS工程中新增Agent UI扩展入口文件。也可在DevEco Studio中通过【New】→【Extension Ability】→【AgentUI】创建。（这里的文件名和目录结构由开发者自行设置）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/mtve-b8dTOOfEIhuIb7-dQ/zh-cn_image_0000002803649033.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EACC096640DF0AA42BCE1B90D1A165BFBAB7C631414023BF042913054129011)

AgentUIExtAbility.ets 需要继承SDK提供的AgentUIExtensionAbility，并按照对应API实现UI扩展生命周期且通用UI扩展会话提供了loadContent()页面加载方法。

**重点关注：**

- UI扩展创建与销毁
- UI会话建立
- ArkUI页面加载
- 任务相关参数接收
- 异常处理及资源释放

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/ilYMv3HJTBiK5F9ng6LRjQ/zh-cn_image_0000002803810437.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F63D9FD7C7A1A52026852C6EE3BD175B296AE8E4E2202C320A46E963D9CD26F)

代码解读：

- 导入SDK能力

| **导入对象** | **作用** |
| --- | --- |
| AbilityConstant | 提供Ability生命周期启动参数类型 |
| AgentUIExtensionAbility | 带界面智能体扩展的基础类 |
| UIExtensionContentSession | UI扩展会话对象，负责加载页面等操作 |
| Want | HarmonyOS组件之间传递目标及参数的对象 |
| BusinessError | 用于读取错误码及错误消息 |
| hilog | HarmonyOS系统日志接口 |

- session.loadContent()：加载ArkUI页面。该方法是将FridgeAgentUI.ets加载至当前UI扩展会话。

#### **注册AgentUIExtensionAbility组件**

打开entry/src/main/module.json5，找到extensionAbilities配置数组，在保留现有端Agent注册的基础上，新增Agent UI的注册。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/wNMusMkySB6UVtzYvSs8dg/zh-cn_image_0000002803810607.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A26992897A1DCE313DEC0A098F82F4B802A2BF27562D62220B3572F2429649F)

配置时需要核对：

- 扩展组件名称与实际文件路径。
- SDK对ExtensionAbility类型的要求。
- 对应页面与资源配置。
- 与现有端Agent的关联方式。

两者关系：module.json5注册该Ability并对外暴露，小艺请求UI卡片时拉起该Ability，由AgentUIExtAbility的onSessionCreate加载对应页面并渲染卡片内容。

#### **开发ArkUI界面**

完成Agent UI扩展组件创建后，需要使用ArkUI开发实际展示的业务页面。本案例创建自定义页面：entry/src/main/ets/pages/FridgeAgentUI.ets

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/2_oU1p4LTHy86605rIUKwg/zh-cn_image_0000002803650941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA3DCE520F2EDBF6BD478328E186A956EB2E2E53EB18BF321BB78C7DBE27738A)

本案例设计三个业务视图：

| **展示类型** | **展示内容** | **交互能力** |
| --- | --- | --- |
| 食材库存 | 食材名称、分类、数量、储存位置、购买日期、到期日期 | 查看详情、刷新库存 |
| 临期食材 | 临期食材、剩余保质期、当前库存 | 查看食材 |
| 食谱推荐 | 推荐菜品、所需食材、库存匹配情况、制作步骤 | 查看食谱详情 |

页面创建完成后，需要通过session.loadContent()方法加载至UI扩展会话。

#### **端Agent与Agent UI关联，通过Ark UI展示对应界面**

整体链路：端Agent通过A2A任务产出物描述需要展示的UI，小艺宿主负责加载UI扩展，UI扩展再将业务参数交给ArkUI页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/umdzWmYOSpKRt_fK8ZAFXw/zh-cn_image_0000002803810891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=91F7FB54493440EB591302627D738F777F2950FF977B86F4F4F5EFF8CA45B6D0)

案例工程文件信息（详见附录）：

| **文件** | **核心职责** |
| --- | --- |
| FridgeAgentExtensionAbility.ets | 接收小艺A2A请求、执行任务、生成并返回UI卡片 |
| FridgeAgentUIExtAbility.ets | 接收小艺传入的卡片参数、创建UI会话、加载ArkUI页面 |
| FridgeAgentUI.ets | 获取业务参数、查询真实食材数据、绘制卡片并处理用户交互 |

- FridgeAgentExtensionAbility.ets
- 在端Agent中定义UI卡片目标
- 首先，在端Agent文件中定义需要启动的UI扩展组件信息，作用于建立UI卡片与目标ExtensionAbility的定位关系。
- 当前工程的代码是：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/v6eUSme_QHupCRgn1KPlgA/zh-cn_image_0000002774491222.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=A943747667006274D252AE6A44BACEBCAB9AD1304FD1B03077DB0849AA1CA341)

| **常量** | **对应位置** | **要求** |
| --- | --- | --- |
| APP_BUNDLE_NAME | AppScope/app.json5 中的 bundleName | 与实际安装应用一致 |
| APP_MODULE_NAME | module.json5 中的模块名称 | 与目标UI扩展所在模块一致 |
| AGENT_UI_ABILITY_NAME | module.json5 中的 UI 扩展 name | 必须准确匹配 |

AGENT_UI_ABILITY_NAME必须与module.json5中实际注册的UI扩展名称一致。如果后续修改应用包名，也需要同步检查APP_BUNDLE_NAME。

- 执行任务并确定需要展示的 UI 视图
- 沿用之前的端A2A Server接收用户任务，收到任务后，端Agent读取用户指令：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/WUTFT98kRGu-NJBFoRSldQ/zh-cn_image_0000002774491242.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=0581AC49D9EFA976A76449A16DF92F3BA8BE2C5EB44AD64C9CA6BAE20F707B96)

- 随后调用：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/YBt2KNGETHmbRuZR5fV2ZQ/zh-cn_image_0000002774820922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=F319537D9ECFB878CC53A7FE2015682A22F7F48ED5B756CDF0386E08EFD3DE4A)

- 业务执行完成后，通过resolveCardVide()确定展示哪个卡片。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/RlW2lUFXSMW971U0Tf_P0Q/zh-cn_image_0000002803980887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0045DD035F2C4C745D6F0FBAB23AEBA639AC2C2360C0377C1030CFA4A3A9BD4)

- 本案例目前定义了三种UI视图：

| **Agent 调用的工具** | **UI 视图** | **页面内容** |
| --- | --- | --- |
| getFoods | all | 全部食材 |
| addFood、updateFood、removeFood | all | 更新后的库存 |
| getExpiringFoods | expiring | 临期食材 |
| recommendRecipes | recipes | 食谱推荐 |

- 例如：如果Agent的执行日志中包含all工具，则返回全部食材视图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/3gI7GPdqQbuioeEBqrgw3w/zh-cn_image_0000002774981552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F6126FFB29DCEA92FCE7BB711D4524371944DF2F9DD07AA861192AB0F9EDC75)

- 构造传递给Agent UI的业务参数。
- 确定视图后，通过项目自定义completeWithCard()用于封装并提交卡片产出物。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/2nKfmxeoR42EZgD5P_4qPQ/zh-cn_image_0000002803981393.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C4DBBCC716BC024C922BD709C51371A766CF1C9EDAF05D7F81CD7E66EB3F42B)

- 例如用户输入：“根据冰箱食材推荐两道菜。”

- 此时业务参数可以是：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/3a1eekJATmC4xthAHIeGQA/zh-cn_image_0000002774821800.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=7001DC03B11A0B178EEE0C7A969A9A4EA81D8FAF5811BBF09D72B4BD096DBA52)

- 上述三个字段的作用：

- view：指定要显示的业务界面。

- query：保留用户原始请求，供页面执行相关查询。

- requestedAt：记录任务请求时间。

- 构造UIExtensionCard，指定UI扩展组件

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/1_Uj-EVpTfOHwRrFEOlYLA/zh-cn_image_0000002804147395.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E26179F23055B2C0AA6D04CDC34F5DE6EC8CE562FDA0A5982E334461434C6D8)

这是关联端Agent与Agent UI的核心步骤，定位UI扩展 + 携带业务上下文。

| 字段 | 当前项目中的具体作用 |
| --- | --- |
| cardId | 为每张卡片生成唯一标识 |
| bundleName | 指定目标应用包名 |
| moduleName | 指定目标应用模块 |
| abilityName | 指定AgentUIExtensionAbility扩展组件 |
| payload | 传递的业务参数 |
| dimension | 声明卡片尺寸，当前为2x4 |
| encrypted | 加密状态声明，当前设置为false |
| summary | 根据业务场景设置卡片摘要 |

- 这里尤其需要关注：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/OPhY-iW-Rs60uoy86aoINg/zh-cn_image_0000002774827924.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D06C86A71D2195DB133680B3B0DE980FAEE27AD3EE6A950BB6FD9C6E880D805)

- 第一行告诉小艺卡片关联哪个UI扩展组件。
- 第二行携带这次应该展示哪种业务视图和用户查询内容。
- 例如：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/DpvERAZPQ2WXWwnUB-8BkQ/zh-cn_image_0000002804147663.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A6472CDBCAE4690AB4068E5E1D3B1589398BB9971CDFE4714779DFC4BBE5305)

- 通过TaskArtifactParam返回卡片信息
- 构造完UIExtensionCard后，将其封装为端A2A的任务产出物。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/9tkGDOv2S-euQ0g5lR0xWw/zh-cn_image_0000002774988414.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC6AB852C78AE5CDAB10F36C1F7F13FEF1772B4110316558967C8DB587603F20)

- TaskArtifactParam 来自：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/kGYHdFZ4QvC1r-PYpEB9Ag/zh-cn_image_0000002774988722.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FFD9C49D1D39D236EBA5F1BCF35FE4B9B661C65EFD836B23AE1E38F1E3656AE)

- 在这个Artifact中包含两个Part。
- Part 1：文字信息

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/K9U-HKzDRTWwykkQgmFeRg/zh-cn_image_0000002803988587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2D9E9EF37D35E53368088319E63FFE8C9F3535BF74EB2F4C6269D4161A6E46B)

- 用于向用户说明任务结果，例如“已根据真实库存推荐2道菜，请查看卡片”。
- Part 2：UI卡片信息

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/w9GVzUDGQAuJjywtbtsRXA/zh-cn_image_0000002804148493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=85DB33EB2FCAB6036B4093A3FAF219AEC3F3A893591E0AB16F3E5AC25D930C26)

- 用于携带AgentUIExtension卡片描述，使小艺能够根据卡片信息定位目标UI扩展。
- 随后调用：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/5Sx-FvYhT7Svl9IxvsczcA/zh-cn_image_0000002774988786.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=007024BD7A91CD458CD365DE61BBFAD0CF307F08272859458F8078B851299086)

addArtifact() 添加的是任务产出物，它本身并不负责执行ArkUI的build()，也不直接加载页面。

- 更新A2A Task状态
- 添加Artifact后，必须在卡片被接收并拉起前保持Task为WORKING，否则终态会取消尚在队列中的CardPart。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/UxG0N38WSS6poRKVcLzLGQ/zh-cn_image_0000002804155229.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D9A9857A37AAA363CC80AAAA10598B52F10E422DEFDF020D3E9E60A0F05499A)

#### **AgentUIExtensionAbility 接收小艺传入的参数**

- 当对应的UI扩展会话建立时，执行：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/TP2LrBfxSYaix8n8Qk3Z7g/zh-cn_image_0000002804155445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC3321C02AB4C201209B1C20843D142F6D8B12A88D9DD7581B5101258B11D652)

- 工程内部方法定义：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/YVk501p3R9isuiM2P0gbSg/zh-cn_image_0000002774835766.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=72A6D53577DBFE73C049457FBDEA7B0BBE1CFC800C153D8BCA9EC0FDF36C48F1)

- 随后执行：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/KyleSHlSQYW5EaJyxsb7Pw/zh-cn_image_0000002804155447.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F66778CFE9C2A45E291291109B0E15B03AE29564EBA65D95A4FF21E8E081CC2)

- 本案例在onSessionCreate()中通过Want.parameters获取小艺宿主传递的卡片payload。发送端写入uiExtensionCard.payload，接收端则尝试从Want.parameters['ability.want.params.payload']读取。
- 解析payload并传递给ArkUI页面
- 接收到payload后，首先提取视图类型和用户查询内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/l_HDtv3qRh689CnduM1Q0Q/zh-cn_image_0000002774835768.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=9663FF68630ABAB7F3FE66F048E215D8DB89299B51D4D8B5B804983A008F72B2)

- 例如，传入：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/3cMoak-_S4-v9xMOO7Z0Lg/zh-cn_image_0000002803995541.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=206B573AB9103D8E605F646E063616CB7C71AFB5EB6B3C1C03346091E0961BC2)

- 解析后得到：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/SD-l3fHOTJymRLiMIKEwLQ/zh-cn_image_0000002803995543.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2CF1A5B8AE845C1FAB55DC5FBB61E0F22548ECF31084E0276DE610F7EC1AB7C)

- 随后创建LocalStorage：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/CEb8Ah6-RT2iBTmisb70ow/zh-cn_image_0000002803995545.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=E60A23A1F6CA1F365DBB0BDFFA09BCB034A52AB5B007F81F4D3E08ED62A20575)

- 两个状态键分别表示：

| LocalStorage Key | 用途 |
| --- | --- |
| agentView | 界面展示类型 |
| agentQuery | 用户原始查询内容 |

- 通过loadContent加载FridgeAgentUI完成参数准备后，执行：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/QEDKXxmwSY-_aPStQXKWZg/zh-cn_image_0000002804159133.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=781ABC91A26B35D504BEA95A8E07E04CA42139390450D1122628109AB543158A)

- pages/FridgeAgentUI指定ArkUI页面。
- storage将视图参数交给页面。
- FridgeAgentUI.ets
- ArkUI页面读取业务参数。

页面入口：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/GUNZratsSUSRr1AbLVQRyQ/zh-cn_image_0000002804159255.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=97235B4CF98006D6FEA190C23E1C8F67953C0575128CEFD34BA4FC5977B44AAD)

- 初始化数据库并加载对应业务视图

页面启动时执行：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/xNtneuA6TGmMUXeCJTBwWg/zh-cn_image_0000002804159339.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B2E00A0CACB7F98AFCF904FC2B2E769A1DB8A8AA29418A958A1B4D35E1606BE)

首先通过validView()校验业务视图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/NHUaSlhsQ-qqDG7iIqZamg/zh-cn_image_0000002774999666.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9E834F206B7800930B6860E6365E8547BB332D37500AB422AD4557D45A5FE0E)

随后执行initialize()：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/Nz3q1H9AT4KduVnGJiFuTw/zh-cn_image_0000002774839718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=34778E791D36ACAE8EF3C41E957C97DAB97F28C7D5060C4F924AD2670B259A7C)

- 初始化数据库并加载对应业务视图

最后，页面通过build()根据view决定显示的业务组件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/aqCG8_DLTymjYxNlDRSrYA/zh-cn_image_0000002803999561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=BACD9AA5FF90F2DC64644EF1AEB65318247AC34EB68C1F5702C5453EFD2F4E19)

#### **真机测试**

开发完成后，需要通过HarmonyOS真机和小艺开放平台验证带界面Agent的运行效果。进入小艺开放平台更新应用信息和AgentCard。

最终效果如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/kz99JCL5QlqmxgdkfOQktg/zh-cn_image_0000002804005067.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=95E6AFC0B079AB3F09E486CF524FC3529FD6510201D4E4A6F81D93A7D2C18BB9)

#### **接入完成检查**

- APP已有Agent能独立处理文本并返回结果；
- AgentExtensionAbility已创建并在module.json5注册；
- AgentCard的Bundle、Module、Ability映射与工程一致；
- 最新HAP已安装到测试真机；
- 小艺开放平台已关联正确APP，并填写真实应用服务名称；
- 创建Agent时已导入AgentCard并保存配置信息；
- 真机测试版本已发布，当前账号在有效测试用户组内；
- HiLog能够看到onData和sendData success；
- 小艺能显示APP Agent的真实回答。

#### **常见问题**

**Q1：****小艺列表里找不到Agent**

**A：**确认真机测试版本已发布，当前账号在已启用用户组中，并检查15天测试有效期。

**Q2：****列表有Agent，但对话没有回复**

**A：**先看HiLog。没有onData时检查Bundle/Module/Ability映射与发布关系；有onData时检查协议解析、APP Agent调用和响应格式。

**Q3：****修改AgentCard后还是旧内容**

**A：**重新导入AgentCard，点击保存，然后重新发布真机测试。

**Q4：****修改了APP包名**

**A：**同步更新APP配置、签名配置和AgentCard的bundleName，重新构建安装应用并重新发布。

**Q5：****开启了文件或位置能力仍不能使用**

**A：**同时检查APP权限声明、运行时授权、平台端插件权限以及A2A消息是否真的处理对应输入类型。

**Q6：****用户发送指令后，小艺持续加载，或者返回文字但没有展示UI。**

**A：**依次检查端A2A请求接收、业务执行、任务状态、UI展示信息、扩展组件启动以及ArkUI页面加载日志。

#### 附录

端A2A拓展示例文件主要如下：**FridgeAgentExtensionAbility.ets、****FridgeAgentUIExtAbility.ets**、**FridgeAgentUI.ets**。开发者可根据示例下载查看[AgentUIExtAbility.zip](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261102170859.46865821245164247537727528332784:50001231000000:2800:B771D27FDC9F4FB4BDF1D409E687E5D0473FC50029BB5E5E271D7EFA86DB40F0.zip?needInitFileName=true)。
