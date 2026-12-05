---
title: "腾讯视频：端A2A Agent协同最佳实践"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/tencent-video-a2a-device-0000002774869432
fileName: tencent-video-a2a-device-0000002774869432
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 端A2A模式Agent"
updated: "2026-11-23 08:20:09"
---
# 腾讯视频：端A2A Agent协同最佳实践

#### **背景**

端A2A（Agent2Agent）指系统级Agent（小艺）与App侧Agent之间直接通信、协同完成任务的能力。与传统的“系统拉起App页面”不同，端A2A下App是以Agent的形态对外提供服务：系统负责意图分发与结果呈现，App负责任务编排和能力的实际执行。对开发者而言，接入端A2A意味着应用入口不再是App图标，而是系统Agent的一句话；对应用而言，这是一条全新的、由系统把持的流量与交互通道。

#### **端A2A Agent的创建与配置**

开发者完成华为HarmonyOS开发者中心应用上架、资质认证后，需在小艺开放平台完成Agent基础创建、开场白引导、隐私协议上传等配置，搭建端侧A2A与小艺Client Agent的通信基础能力。

#### **Agent创建**

登录[小艺开放平台](https://developer.huawei.com/consumer/cn/hag/hagindex.html?isInFrame=true&lang=zh_CN#/agentHome/square)，选择【新建项目】-【端A2A模式】；

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/uIFG9famTHqGBIRsYHL8-g/zh-cn_image_0000002804454731.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=905AD6EC4C5A5923AF42F7612487DE51563204CB720CD9A6B22828D2AA6957E1)

关联在鸿蒙开发者平台注册的鸿蒙应用，并绑定在应用侧声明的AgentExtensionAbility（module.json5）；

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/G1R6TuOvR0S5z4YUreK1wA/zh-cn_image_0000002775135410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=D06C717FC441F63A0EED8FD1FC6799359F53EA0C288A037C1CF4745745982C3A)

导入AgentCard，完成端A2A Agent初步创建；进入Agent后，可以根据业务需要，配置Agent的开场白&引导语，如需要更新Agent描述重新上传AgentCard即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/LS2eDcQBQxW3CDJ8zG_3Jw/zh-cn_image_0000002775135474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BD6D6FEA6A55712EAD6779DA6CC6E31F45ECCD52EAD9E9B741966C44987D528)

#### **AgentCard**

AgentCard是一个描述Agent能力的JSON文件，充当Agent的"名片"。它使得客户端（或其他Agent）能够发现并理解一个Agent提供了什么样的功能。工程配置上，AgentCard需要放在base/profile/agent_config.json中，在Agent创建时选择导入即可。

```
{
    "agentCards": [
        {
            "agentId": "Your Agent ID",
            "name": "腾讯视频AI小助理",
            "description": "你的追剧搭子",
            "version": "1.0.0",
            "iconUrl": "https://www...",
            "provider": {
                "organization": "Tencent"
            },
            "capabilities": {
                "streaming": true,
                "pushNotifications": true,
                "stateTransitionHistory": true,
                "extension": "extension",
                "extendedAgentCard": true
            },
            "defaultInputModes": [
                "text/plain",
                "application/json"
            ],
            "defaultOutputModes": [
                "text/plain",
                "application/json",
                "text/html"
            ],
            "skills": [
              {
                "id": "demo.video.search",
                "name": "影视内容检索（示例）",
                "description": "根据用户自然语言描述检索影视内容，返回结果列表供用户进一步选择。不负责会员开通、支付、账号与权益类问题。",
                "tags": ["影视", "找片", "内容检索"],
                "examples": [
                  "最近有什么好看的剧",
                  "想看个悬疑的",
                  "那个谁演的那部剧叫什么来着",
                  "有没有适合周末看的",
                  "换个类似的"
                ],
                "inputModes": ["text/plain"],
                "outputModes": ["text/plain", "application/json"]
              }
            ],
            "category": "video",
            "appInfo": {
                "deviceTypes": [
                    "phone",
                    "tablet"
                ],
                "minAppVersion": "9.04.45"
            }
        }
    ]
}
```

核心字段说明：

| **字段** | **必填** | **说明** |
| --- | --- | --- |
| agentId | 是 | Agent唯一标识 |
| name / description | 是 | Agent名称和描述，会在Agent设置页展示 |
| version | 是 | AgentCard版本 |
| iconUrl | 是 | Agent图标的URL |
| provider | 否 | 提供方信息 |
| capabilities | 否 | 能力开关 |
| defaultInputModes | 是 | Agent在所有技能中支持的默认输入交互模式（媒体类型） |
| defaultOutputModes | 是 | Agent支持的默认输出媒体类型 |
| skills | 否 | 技能列表 |
| category | 否 | 分类 |
| appInfo | 是 | 需要配置Agent支持露出的设备类型与支持的最低版本 |

**skill介绍**

skill是Agent能够执行的具体能力单元，是**意图能否被正确分发到端侧的关键**。

| **字段** | **作用** |
| --- | --- |
| id | 技能唯一标识 |
| name / description | 技能名与能力描述 |
| tags | 检索标签 |
| examples | 典型用户问法样例 |
| inputModes / outputModes | 该技能支持的MIME |

设计建议：

一个业务场景一个skill：粒度太粗会导致分发不精准，太细则维护成本高；

examples要覆盖真实口语：这是分发命中率最高的杠杆，建议覆盖中文常见说法、省略说法、模糊说法；

description写清能力边界：既说明能做什么，也说明不做什么，减少误分发。

#### **端A2A通信**

#### **Agent进程**

端侧Agent运行在**独立的****Agent进程**，与主App进程隔离。这是鸿蒙端A2A的基础进程模型。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/rMCB2x4lT-GB4eVz011few/zh-cn_image_0000002804227017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=70402A8E8D1A04E1831E159E922DBF2939E50B456A60AF893BD8AA245EA6F8BC)

**设计原则**

端侧Agent运行在独立进程，目的为了与主进程解耦可避免App退后台或被杀时影响Agent可用性；同时系统拉起Agent的成本更低，Agent服务进程更加轻量级。

既然Agent服务运行在单独进程，必然带来一定的约束，以腾讯视频为例，腾讯视频端A2A Agent需要调用主进程相关服务能力，因此涉及到Agent进程与App进程的跨进程通信，这里腾讯视频与鸿蒙侧就进程间通信方案进行深入合作，最终设计兼具性能&可靠性的技术方案，详情见进程间通信一节。

**生命周期**

从API 24开始，系统支持开发者使用AgentExtensionAbility创建Agent服务，这也是端A2A Agent服务入口，需要在App模块下的module.json5配置文件中注册，type标签需要设置为"agent"，srcEntry标签表示当前ExtensionAbility组件所对应的代码路径。

```
{
    "name": "Your AgentExtAbility",
    "icon": "Your Agent Icon",
    "description": "Your Agent Description",
    "type": "agent",
    "srcEntry": "Your AgentExtAbility Code Path",
    "exported": true,
    "metadata": [
      {
        "name": "ohos.extension.agent",
        "resource": "$profile:agent_config"
      }
    ]
  },
```

开发者需要继承AgentExtensionAbility实现自己的Agent服务，并实现必要的生命周期函数。

| **生命周期函数** | **职责** |
| --- | --- |
| onCreate | Agent服务创建回调，早于onConnect，可在此函数中做初始化逻辑 |
| onConnect | 小艺与Agent服务建立连接 |
| onData | 接收小艺发送数据，包括请求、清空上下文等事件，详情见第4章 |
| onDisconnect | 小艺与Agent服务断开连接 |
| onDestroy | Agent服务销毁 |

这里开发者需要注意的是，**目前****AgentExtensionAbility只能在API 24及以上的设备调用，低于API 24的设备需要加API保护策略**，防止在低API设备上调用导致Crash 影响用户体验。

#### **进程间通信**

在**设计原则**小节中介绍了进程间通信的设计出发点，Agent进程与主进程之间需要可靠的双向通信。常规的IPC方式，是可以通过系统提供的IPC/RPC （[文档中心](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ipc-rpc-development-guideline)）来绑定远端服务代理，启动服务需要依赖UIAbilityContext，但在Agent进程中无法获取UIAbilityContext，因此无法通过IPC Kit在Agent进程中拉起主进程。

由于系统限制，在不依赖UIAbilityContext的情况下，可供选择的方案有：[公共事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/common-event-subscription)和文件共享。

**公共事件**

动态订阅是**基于系统公共事件广播，属于轻量指令通道**。当应用在运行状态时对某个公共事件进行订阅，在运行期间如果有订阅的事件发布，订阅了这个事件的应用将会收到该事件及其传递的参数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/w3onFuEVSnq8DBt7aqxZLA/zh-cn_image_0000002775074630.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6730472636E41D48E5A4C68F963C26A4E9159169A0795EEC905C5FD5ECC91C0)

- 优势
  - 系统能力，不需要自建通道；
  - 延迟低，异步即时分发。
- 劣势
  - 不保证送达、不保证顺序；
  - 进程间通信传输数据大小存在限制，订阅者接收到的公共事件数据，数据大小不超过64KB；
  - 高频下发不可靠，每次都过系统进程IPC中转，高频场景存在合并/丢弃风险，还会给系统加负担；
  - 当应用处于后台时，无法接收到动态订阅公共事件。

**共享文件**

共享文件的思想是指**应用内多个进程共享同一个沙箱路径**，生产者和消费者共同维护一个沙箱路径，生产者负责往此路径写入文件，消费者通过创建Watcher对象，用于监听文件或目录的创建、删除、修改等变动事件，取出对应的文件消费，并负责清理被消费的文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/AeAp4ME6Sq6Qpmglv_nOgA/zh-cn_image_0000002774915074.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=CABF5EE7290F212E6D7A317FDC591B46B95347F12EEE5ABC7209C9736C3B4B4F)

- 优势
  - 顺序完全可控，文件名通过时间戳 + 序号控制，不需要额外排序逻辑；
  - 无载荷上限约束，不受公共事件数据量的系统限制，长文本、大JSON都可传输。
- 劣势
  - 当应用处于后台进程冻结期间，数据会直接丢失；
  - 需要自建通道，开发者自行实现原子读写、全量扫描、兜底轮询、幂等消费、清理策略等逻辑，接入成本较高；
  - 高频小文件读写会带来短时的IO和CPU消耗。

**进程保活**

无论使用公共事件，还是共享文件，当主进程在后台被系统冻结后，整个IPC通道会彻底瘫痪，这是鸿蒙系统限制：**应用进入后台超过****5s****，系统会将应用进程冻结，保证系统功耗不受影响。**

这里腾讯视频与鸿蒙进行深度合作，在Agent请求期间，Agent进程通过发送backgroundLaunch A2A报文给小艺，小艺通过意图框架在后台拉起App进程，保证在流式输出的过程中，App进程始终处于活跃状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/pEA-n1QwTLeIY46y_aeRZA/zh-cn_image_0000002804237433.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=26708873CF1E6335D2FA8890019A1CA803BB99ECD08CE8D398C83FAFB9E36C1F)

主进程需要在profile/insight_intent.json中注册意图，并创建意图入口函数，保证主进程可用性。

```
{
  "intentName": "StartNavigate",
  "domain": "NavigationDomain",
  "intentVersion": "1.0.1",
  "srcEntry": "Your Intent Implemention",
  "uiAbility": {
    "ability": "AppAbility",
    "executeMode": [
      "background"
    ]
  }
}
```

**总结**

结合常规Agent从接收请求到响应数据流式下发的流程，采用双通道IPC设计，请求下发、状态变更、取消指令等**小数据量、高时效**的指令，采用公共事件方式；SSE流式数据帧和状态帧等需要保证有序和高可靠性，采用共享文件方式。

| **维度** | **公共事件** | **共享文件** |
| --- | --- | --- |
| 送达保证 | 不保证 | **落盘即保证** |
| 顺序 | 不保证 | **可控保序** |
| 载荷 | 有上限（64KB） | 基本不限 |
| 延迟 | **低** | 中 |
| 实现成本 | **低** | 中 |
| 适用 | 轻量信号、指令 | 可靠数据流、有序数据 |

通过性能测试，公共事件和文件共享进程间通信传输耗时分布如下，开发者可根据实际业务场景决策使用。

文件共享通道长尾耗时持续优化ing

| **通道** | **P50** | **P90** | **P99** | **均值** |
| --- | --- | --- | --- | --- |
| 公共事件 | 2ms | 6ms | 7ms | 3.2ms |
| 共享文件 | 3ms | 5ms | 44ms | 4.7ms |

#### **端A2A请求**

A2A请求从小艺侧下发，端A2A接收请求消息在AgentExtensionAbility # onData接收，同时依赖openJiuwen A2A对原始数据二次处理，腾讯视频侧按照请求类型分发至不同处理器，具体请求类型如下：

#### **普通请求**

从用户消息的首个文本片段提取Query文本，通过公共事件将具体请求发送至App进程，腾讯视频侧Agent服务通过意图识别决策，完成响应数据流式下发。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/RlvQPlVyTHC3K6xfv-_lfw/zh-cn_image_0000002775296344.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF90747155885F02E5417A58271EB07710ADE253DA455F5232385986D910F3B8)

#### **Suggestion**

Suggestion是系统侧的“感知建议”操作，触发时机是**在宿主****App处于前台时唤醒小艺，给用户推荐腾讯视频特色SUG**。端A2A在接收到推荐词请求（getSuggestions）时，由腾讯视频侧SUG服务基于页面上下文信息进行推荐生成和排序，并通过A2A报文将推荐词发送至小艺侧渲染。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/zfV6l_byR8iPeSZUz7zleQ/zh-cn_image_0000002774922512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=B495A0E516E958F55CF2931A4E52782803E0A7CBD0E0D1DA5EDF6C3016F3C5A4)

#### **其他**

| **请求** | **事件** | **处理** |
| --- | --- | --- |
| 取消 | CANCEL | 系统中断进行中的任务，停止当前请求，关闭流式下发 |
| 上下文清理 | CLEAR_CONTEXT | 清空多轮会话状态 |

#### **端A2A帧渲染**

Agent流式下发响应数据，每一次回包可以看做一帧，主要分为以下几种：状态帧、文本帧、卡片帧。每次请求由客户端（小艺）创建Task，服务端（腾讯视频Agent）更新Task状态，此时发送的为状态帧；一段文本可以分为多次回包下发，此时发送的为文本帧，客户端接收后以打字机的效果呈现；图文混排中间穿插的卡片由服务端提供的原生ArkTs View，在小艺提供的UIExtensionCard容器中渲染。

#### **状态帧刷新**

状态帧用于驱动对话界面的阶段呈现。一轮对话被建模为一个任务（Task），以taskId标识；腾讯视频Agent维护该任务状态机从发起请求到回包上屏的完整状态流转，并在状态发生变化时通过状态帧回传给系统Agent。**状态帧需要做到少而准，只在任务状态真正改变时才刷新**，不需要每个数据分帧都刷新一次，避免造成UI持续抖动，且只回答“现在到哪一步了”，不承载任何内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Df_NFzoFSPa7_3kDaWIR9g/zh-cn_image_0000002774925358.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AF119C688E00BC75E5CBBC264F8BD701B3E6535128E727A549838E0C267D7ED)

**实践要点**

- 状态幂等性刷新

多次刷新相同状态直接丢弃，避免界面无谓重绘与抖动。同时要防止状态回退，已进终止态（完成/取消/失败）的任务，任何迟到的回包都不能把它拉回working，Agent侧应维护当前状态水位，刷新前先比对。

- 会话级串行

同一时刻只允许存在一个执行期任务。新请求到达时先检查有没有执行中的旧任务，有则先取消再新建，这样做的好处是状态机简单、无竞态，而且符合现代Agent的通用形态，多轮并行状态难以维护。

- 取消必须级联

无论cancel是从小艺侧还是Agent侧发起，不只是改状态这一件事，还要把本次任务派生出的在途动作一并终止：尚未完成的后台请求、等待中的异步回调、已排队但未消费的数据、仍在运行的轮询或定时器。少停任何一项，都可能造成“已取消却又产生新结果”或“已取消的内容重新上屏”这类状态污染。

- 任务超时取消

若回包长时间没有更新，任务会一直停在working，无法自动结束当前会话。建议增加任务级超时上限：超时后按failed收口并给出提示，避免任务悬挂。

#### **文本帧渲染**

**普通文本**

服务端以SSE分帧下发，每个分片落到A2A part的文本字段，每帧带两个关键标记：追加标记（append）决定是拼接还是重建，最后一帧标记（lastChunk）用于结束打字效果，客户端按帧追加而非整包替换。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/p6CFNt5GQwSdy2WAIGrZVg/zh-cn_image_0000002804245417.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=AED36317898630FBB66B4F436A6590BF3FB13B4D39D7BBBBC70CF979856E53A2)

文本渲染以及打字机效果由小艺实现，端A2A Agent只需要将文本帧透传至小艺即可。

**StepInfo**

StepInfo一般代指文本在系统胶囊中渲染，**需要区别正文****Artifact****，StepInfo****只能通过状态更新（TaskStatus Update****）来触发**，对于宿主App是否处于前台，实现方式不同。

- 宿主App不在前台

目标应用不在前台则原生操控走端A2A的jump指令，即jump.overlayMode = "capsule"，可以通过设置DeepLink跳转至宿主App。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/6CMkJtQPTTmKTGV6FDbdHg/zh-cn_image_0000002804405547.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D1AF4D0EDC6D1744AD7A23B11FD3B04427FD7B7D411D802B859E2F954DA0DCC)

- 宿主App在前台

当宿主App在前台时，某一帧文本需要在系统胶囊中渲染，首先需要发送displayPanel原生操控报文，告知系统下一帧要在胶囊中渲染，系统准备好之后，会通过端A2A 链路发送readyReceive事件给到端侧Agent，后续所有StepInfo中的文本内容都会渲染在系统胶囊，如果再次发送普通文本消息，则小艺面板会再次展开。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/2UEMBO_TS86rmoV6VcmFrA/zh-cn_image_0000002804246117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=61C319A983B90D9F1DBF56165357E1172993A08038935FFDB50A6C2942201673)

#### **卡片帧渲染**

目前端A2A支持渲染原生ArkTs View，由CP侧提供。通过端A2A返回uiExtensionCard动态卡片渲染指令报文，小艺会拉起端侧AgentUIExtensionAbility执行卡片渲染。

**uiExtensionCard**

动态卡片渲染指令，CP侧定义卡片所在应用包名和模块名，以及卡片的规格尺寸、渲染数据等关键信息，小艺基于此信息拉起CP侧指定的页面渲染，实现流式输出过程中图文混排效果。

| **字段** | **类型** | **必填** | **说明** |
| --- | --- | --- | --- |
| bundleName | string | 是 | 渲染卡片的应用包名 |
| moduleName | string | 否 | 应用模块名 |
| abilityName | string | 否 | CP 侧自定义AgentUIExtensionAbility 名称 |
| payload | string | 否 | 卡片内容数据，最终小艺会透传给渲染方，格式由渲染方定义 |
| dimension | string | 否 | 卡片尺寸规格，格式为行数x列数，如 2x2、2x4、4x4 |
| encrypted | bool | 否 | payload 是否加密 |
| summary | string | 否 | 卡片摘要，用于上下文存储和风控，不渲染给用户 |

**AgentUIExtensionAbility**

AgentUIExtensionAbility负责向小艺返回自定义 UI 卡片内容，**在****Agent****需要以卡片形式呈现内容时使用**，通常一个AgentUIExtensionAbility对应一个卡片，仅限在API 24及以上的设备使用。

| **函数** | **职责** |
| --- | --- |
| onCreate | Ability初始化时触发 |
| onSessionCreate | 小艺请求加载UI卡片时触发 |
| onForeground | 卡片切换到前台时触发 |
| onBackground | 卡片切换到后台时触发 |
| onSessionDestroy | 卡片会话销毁时触发 |
| onDestroy | Ability销毁时触发 |

onSessionCreate是 AgentUIExtensionAbility核心函数，必须实现。**当小艺请求加载****Agent UI****卡片时，通过session.loadContent****加载指定ArkTs****页面**，其中payload字段中的数据会由小艺透传至AgentUIExtensionAbility，在onSessionCreate的want.parameters中获取，由渲染方处理。

```
override onSessionCreate(want: Want, session: UIExtensionContentSession) {
    let storage: LocalStorage = new LocalStorage()
    // 获取小艺透传的渲染数据
    const payload = (want.parameters?.['ability.want.params.payload'] as string) ?? ''
    // .....
    try {
      session.loadContent('Your AgentUI Path', storage)
    } catch (error) {
      AgentLog.e(`${TAG} [onSessionCreate] loadContent failed: ${(error as Error).message}`)
    }
}
```

建议开发者在设计渲染引擎时，将解析和渲染分类，AgentUIExtensionAbility只负责解析和分发渲染数据，页面侧负责具体渲染，便于扩展新的卡片类型。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/q56K0fR9TK68ngDQ9cZozA/zh-cn_image_0000002804406943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=49AB7AAF71B4883C8F746DDE21357A163E110770F0E3088F492A411308145FB0)

**AgentUI 卡片配置**

在App级别的module.json5中，注册AgentUIExtensionAbility，type为agentUI，exported设置为true。

```
{
    "name": "Your AgentUIExtensionAbility Name",
    "srcEntry": "Your AgentUIExtensionAbility Code Path",
    "description": "$string:AgentUIExtensionAbility_desc",
    "label": "$string:AgentUIExtensionAbility_label",
    "type": "agentUI",
    "exported": true
}
```

AgentUIExtensionAbility对应的Agent UI卡片，需要在profile/main_pages.json中配置，注意这里Agent UI卡片需要声明为页面，通过@Entry标记。

```
{
  "src": [
    "agent/pages/AgentUICard",
    // .....
  ]
}
```

#### **A2A协议转换**

腾讯视频Agent作为端A2A中的服务端，需要将腾讯视频端侧自建数据模型，转换为状态帧和数据帧，即openJiuwen A2A协议中的TaskStatus与Artifact，通过其A2A Server接口下发至小艺，用于更新页面状态以及内容上屏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/x6881gEYSNiJB2xgdaMc7Q/zh-cn_image_0000002774930198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B3714F8AF65096E40E6601C7B729012E358724F779B92268FB44383742762E0)

整个A2A协议转换是双向的，既要把腾讯视频侧Agent响应转换为系统能消费的帧数据下发，尤其涉及到卡片数据帧的转换，需适配uiExtensionCard动态卡片指令；也要把系统下发的A2A请求翻译成业务可执行的指令和请求。

#### **腾讯视频端A2A能力介绍**

#### **Agent广场**

Agent广场是鸿蒙系统侧的Agent发现与启用入口，承载第三方Agent的上架、分发与调用。用户通过小艺即可发现并启用各类Agent，无需安装独立应用，实现"一次接入、系统级分发"。腾讯视频AI小助理是通过端A2A（Agent-to-Agent）模式接入广场的三方Agent，用户在小艺中启用后，通过自然语言提问，小艺调度腾讯视频Agent，由腾讯视频侧返回结构化内容，可一键触达至播放底层页沉浸式看剧。

#### **OnAppChips**

onApp Chips指用户在应用内唤起Agent时， 建议结合当前页面上下文信息（正在播放的内容、所在频道、所在页面）动态推荐相关SUG，方便用户快捷发起提问，降低用户输入成本，提升用户使用率。

#### **端指令**

小艺将指令相关意图分发至腾讯视频Agent，腾讯视频端侧通过Function Call机制执行操作指令，实现"一句话操作应用"。

#### **总结**

厂商AI生态正从零散的单点对接走向开放共生。依托A2A，开发者一次接入即可实现能力自主生长，不必为每个系统级AI重复定制接口。对业务而言，它带来三处实打实的收益：链路更短、响应更快，敏感数据更多留在设备本地；系统助手可直接复用应用已打磨好的界面，让App内外体验保持一致；应用Agent得以独立注册与演进，不再受制于厂商的适配节奏。

更重要的是，它验证了一条路线——先建体系、再长业务。当Agent之间的协作有了统一契约，AI ToC才真正从“App 内智能”迈向“跨应用、端云协同的系统级智能”。
