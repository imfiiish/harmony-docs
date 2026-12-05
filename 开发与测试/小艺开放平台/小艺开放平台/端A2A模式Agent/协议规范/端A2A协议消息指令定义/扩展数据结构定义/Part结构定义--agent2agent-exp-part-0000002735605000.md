---
title: "Part结构定义"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/agent2agent-exp-part-0000002735605000
fileName: agent2agent-exp-part-0000002735605000
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 端A2A模式Agent > 协议规范 > 端A2A协议消息指令定义 > 扩展数据结构定义"
updated: "2026-11-02 09:09:51"
---
# Part结构定义

#### Part <url> 类型扩展

在线文件通过url、filename、mediaType描述，支持双向传递。

| 字段名 | 类型 | 说明 |
| --- | --- | --- |
| url | string | 文件地址 |
| filename | string | 文件名，含扩展名 |
| mediaType | string | 文件MIME类型，见下方类型说明 |

支持的mediaType类型：

| 类型 | mediaType |
| --- | --- |
| JPEG图片 | image/jpeg |
| PNG图片 | image/png |
| GIF图片 | image/gif |
| WebP图片 | image/webp |
| BMP图片 | image/bmp |
| PDF文档 | application/pdf |
| 其他文档 | application/octet-stream，配合filename扩展名识别具体类型，例如doc、ppt等 |
| CSV数据 | text/csv |

#### Part <data> 类型扩展

part.data是本协议扩展的核心载体。**互斥规则：同一个****Part****的****data****内每次仅携带以下字段中的一个；不同****Part****可携带不同的****data****字段，并列存在于同一Artifact****中。**

| 字段名 | 类型 | 方向 | 说明 |
| --- | --- | --- | --- |
| thinking | string | Agent发送至小艺 | 思考过程增量文本。 |
| suggestions | array | Agent发送至小艺 | 推荐操作列表。 |
| uiExtensionCard | object | Agent发送至小艺 | 动态卡片渲染指令。 |
| uiSession | object | 双向 | UI会话生命周期管理指令。 |
| tts | object | 双向 | TTS播报控制指令。 |
| ttsText | string | Agent发送至小艺 | TTS播报文本，与同artifact内的text part关联。同一artifact内只要有任意part包含data.ttsText，则-发声内容以ttsText为准。 |
| getSuggestions | object | 小艺发送至Agent | chips推荐场景感知信息，请求Agent返回推荐内容。 |
| error | object | 双向 | 错误信息。 |
| jump | object | Agent发送至小艺 | 跳转指令。 |
| backgroundLaunch | object | Agent发送至小艺 | 拉起应用后台进程。 |
| displayPanel | object | Agent发送至小艺 | 用于小艺onApp对话场景下，Agent告知小艺意向呈现的形态。 |
| readyReceive | object | 小艺发送至Agent | 用于小艺onApp对话场景下，小艺告知Agent已经准备好接收后续消息。 |
| openingTexts | object | Agent发送至小艺 | 用于动态生成开场白和引导语场景，Agent返回给小艺生成的开场白和引导语。 |

**append****与****lastChunk****字段说明：**

| 字段名 | 类型 | 说明 |
| --- | --- | --- |
| append | boolean | true表示本帧内容追加到同一artifactId的上一帧；false表示覆盖。 |
| lastChunk | boolean | true表示当前artifact的最后一帧，之后不再有该artifactId的更新。 |

**thinking**

思考过程增量文本，先于正文返回，支持append / lastChunk控制分片。

| 字段名 | 类型 | 方向 | 说明 |
| --- | --- | --- | --- |
| data.thinking | string | Agent发送至小艺 | 思考过程增量文本。 |

**suggestions**

推荐操作列表，条目含展示文本及回复或跳转动作。

| 字段名 | 类型 | 方向 | 说明 |
| --- | --- | --- | --- |
| suggestions[].text | string | Agent发送至小艺 | 推荐项展示文本。 |
| suggestions[].reply | string | Agent发送至小艺 | 回复类动作，与jump二选一。 |
| suggestions[].jump | object | Agent发送至小艺 | 跳转类动作，与reply二选一，结构见[【其他结构定义】](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/agent2agent-exp-other-0000002765284431)。 |

**uiExtensionCard**

动态卡片渲染指令，触发端侧AgentUIExtensionAbility渲染。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| cardId | string | Agent发送至小艺 | 是 | 卡片id，标识卡片。 |
| bundleName | string | Agent发送至小艺 | 是 | 渲染卡片的应用包名。 |
| moduleName | string | Agent发送至小艺 | 否 | 应用模块名。 |
| abilityName | string | Agent发送至小艺 | 否 | AgentUIExtensionAbility名称。 |
| payload | string | Agent发送至小艺 | 否 | 卡片内容数据，透传给渲染方，格式由渲染方定义，对应卡片传参ability.want.params.payload。 |
| dimension | string | Agent发送至小艺 | 否 | 卡片尺寸规格，格式为列数x行数，如2x2、2x4、4x4。 |
| encrypted | bool | Agent发送至小艺 | 否 | payload是否加密。 |
| summary | string | Agent发送至小艺 | 否 | 卡片摘要，用于上下文存储和风控，不渲染给用户。 |

**uiSession**

UI会话指令，管理长时任务和屏幕操控的完整生命周期。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| action | enum | 双向 | 是 | 动作类型，见下方枚举说明。 |
| uiSessionState | enum | 小艺发送至Agent | 否 | uiSession当前状态，小艺发送至Agent方向的消息携带。枚举值见下方说明。 |
| capsuleText | string | Agent发送至小艺 | 否 | 状态胶囊文字，仅CAPSULE_UPDATE时携带。 |
| config.initialText | string | Agent发送至小艺 | 否 | 初始化展示信息，仅CREATE携带。 |
| config.jump | object | Agent发送至小艺 | 否 | 跳转目标，仅长时任务CREATE携带，结构见[【其他结构定义】](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/agent2agent-exp-other-0000002765284431)。 |
| config.screenControl.userTakeover | bool | Agent发送至小艺 | 否 | 是否支持用户接管屏幕控制权；字段存在即表示申请屏幕操控模式，仅CREATE携带。 |
| config.screenControl.autoResume | bool | Agent发送至小艺 | 否 | 用户接管后是否支持自动恢复Agent操控，仅CREATE携带。 |
| error.code | string | 双向 | 否 | 错误码，仅ERROR携带。 |
| error.message | string | 双向 | 否 | 错误描述，仅ERROR携带。 |

**uiSession枚举说明：**

| 枚举值 | 适用模式 | 说明 |
| --- | --- | --- |
| WORKING | 长时任务 | uiSession已就绪、运行中。 |
| AGENT_CONTROL | 界面操控 | Agent持有屏幕控制权。 |
| USER_TAKEOVER | 界面操控 | 用户已接管屏幕控制权。 |
| CLOSING | 两者共用 | uiSession正在关闭。 |

**uiSession.action****枚举 — (Agent****发送至小艺)****：**

| 枚举值 | 说明 |
| --- | --- |
| CREATE | 申请建立UI会话，携带config声明能力，仅在建立时出现一次。 |
| CAPSULE_UPDATE | 更新状态胶囊文字，携带capsuleText。 |
| HANDOVER | 申请将屏幕控制权交给用户。 |
| RESUME_APPLY | Agent申请恢复屏幕操控，小艺需在超时内回复确认，否则小艺发送ERROR。 |
| RESUME_DECLINED | 回复无法恢复操控，响应RESUME_PROBE。 |
| DESTROY_APPLY | Agent申请关闭UI会话，小艺需在超时内确认回复DESTROY，否则小艺发送ERROR。 |
| ERROR | 局部错误通知，Part中携带data.error.code / data.error.message；备注：不影响整体操控，task不终止。 |

**uiSession.action****枚举 — (****小艺发送至Agent)****：**

| 枚举值 | 说明 |
| --- | --- |
| READY | 确认会话就绪，可开始操控。 |
| TAKEOVER | 通知Agent用户已接管屏幕控制权。 |
| RESUME_NOTIFY | 通知Agent可以恢复操控。 |
| RESUME_PROBE | 问询Agent当前是否具备恢复操控的条件。 |
| DESTROY | 关闭UI会话。作为对DESTROY_APPLY的确认回复，或小艺主动发起关闭；Agent收到后返回TASK_STATE_COMPLETED。 |
| ERROR | 指令处理失败通知，携带data.error.code / data.error.message。 |

**tts**

TTS播报控制指令，用于Agent自主TTS播报场景下与小艺协同。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| action | enum | 双向 | 是 | STOPPED（Agent发送至小艺，TTS播报完成通知）/ STOP（小艺发送至Agent，要求停止TTS播报）。 |

**ttsText**

TTS播报文本，与同artifact内的text part关联。非必填，仅当播报内容与展示文本不一致时填写。同一artifact内只要有任意part包含data.ttsText，则发声内容以ttsText 为准。

| 字段名 | 类型 | 方向 | 说明 |
| --- | --- | --- | --- |
| data.ttsText | string | Agent发送至小艺 | TTS播报文本。 |

**error**

错误信息，用于在Part中传递错误详情，供调试和定位，不直接呈现给用户。

| 字段名 | 类型 | 方向 | 说明 |
| --- | --- | --- | --- |
| data.error.code | string | 双向 | 错误码。 |
| data.error.message | string | 双向 | 错误描述。 |

**getSuggestions**

chips推荐场景下小艺向Agent请求推荐内容时携带的感知信息。Agent根据感知信息返回suggestions推荐列表。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| foregroundApp | string | 小艺发送至Agent | 否 | 前台应用包名。 |
| browserContexts | array | 小艺发送至Agent | 否 | 前序浏览上下文记录。 |
| currentScreenContent | object | 小艺发送至Agent | 否 | 当前屏幕caption内容。 |
| intentLabels | array | 小艺发送至Agent | 否 | 意图标签列表。 |

**jump**

跳转指令，只在state帧可用。且支持跳转后拉起小艺onApp形态。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| overlayMode | string | Agent发送至小艺 | 否 | 是否跳转APP后，以onAPP形态覆盖在APP上,none不拉起，capsule胶囊态，panel半屏态。 |
| executeIntent | object | Agent发送至小艺 | 否 | 非必选。意图调用。 |
| deepLink | object | Agent发送至小艺 | 否 | 非必选。跳转应用deeplink。 |

overlayMode为capsule时必须在同一帧带上parts[].text。overlayMode为none或panel时，不做要求。在status帧使用跳转时，overlayMode为capsule时对应原生操控场景，小艺变为状态胶囊。

**backgroundLaunch**

在status中使用，用于小艺在前台时拉起应用后台进程，通过意图框架实现，需要应用实现对应意图,且需要验证bundleName。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| bundleName | string | Agent发送至小艺 | 是 | 应用包名。 |
| intentName | string | Agent发送至小艺 | 是 | Intent名称。 |
| executeMode | string | Agent发送至小艺 | 是 | 执行模式，固定为background。 |
| intentParam | object | Agent发送至小艺 | 是 | Intent参数。 |

**displayPanel**

在status中使用，用于小艺onApp对话场景下，Agent告知小艺意向呈现的形态，可选halfScreen和capsule，分别对应半屏态和胶囊态。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| panelStyle | string | Agent发送至小艺 | 是 | halfScreen或capsule。 |

**readyReceive**

在status中使用，用于小艺onApp对话场景下，小艺在接收到displayPanel指令并处理后，准备好接收Agent的后续消息，同时会带小艺最终决定的呈现形态。Agent在接收到该指令后下发的文本才可以在小艺展示出来。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| panelStyle | string | Agent发送至小艺 | 是 | halfScreen或capsule。 |

**openingTexts**

动态生成开场白和引导语场景，用于Artifact中。Agent返回给小艺生成的开场白和引导语，开场白和引导语都是可选的，如果没有返回开场白，则小艺会展示在创建Agent时agent_card中配置的默认开场白。引导语条数1-3条、字数范围（最多30个字符）、引导语只支持纯文本，不支持superlink、deeplink等跳转。

| 字段名 | 类型 | 方向 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| openingText | string | Agent发送至小艺 | 否 | 开场白详细内容。 |
| openingQuestions | array | Agent发送至小艺 | 否 | 引导语内容数组，最多3条。 |
