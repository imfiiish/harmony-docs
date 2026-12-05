---
title: "调试与预览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/debug-and-preview-workflow-0000002765445953
fileName: debug-and-preview-workflow-0000002765445953
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 其他模式Agent > 云工作流模式"
updated: "2026-11-02 09:09:18"
---
# 调试与预览

#### 使用调试台

你可以通过Agent的编排页面进入调试台，操作步骤如下：

1. 在Agent编排页面右侧的调试与预览区域，发送一条消息内容开始与Agent对话；

2. 在收到Agent响应后，点击右上角的调试选项进入调试台页面。

进入调试台页面后，默认展示当前消息的响应过程，你可以筛选或选择查看之前某次对话的响应过程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/_2A-07IcTDmKnOKzBXaMfw/zh-cn_image_0000002735766662.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A912D27C5EBCF008D14C2782B4C32BE5B08EDED21CA3DE15C4AF366C492C8A4)

#### 调试信息说明

调试台中展示每轮对话运行的全链路，包括调用流程、每个节点的状态和耗时等节点详情、节点的输入和输出等信息。

#### 基础信息

页面默认展示当前会话的信息，开发者也可以通过会话时间来筛选会话，例如查看某一天所有运行的会话。会话详情区域用于了解会话的概览数据，例如会话整体耗时、消耗的token数量是否超出预期等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/0nY5yvqFRE2dOwYAb7av-g/zh-cn_image_0000002735606800.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=75389A729FF80394D349AC0BD5229770DBC2EF2A110E4C79E40DE3DAB80A45D4)

| **参数** | **说明** |
| --- | --- |
| **耗时** | 响应返回的整体耗时，即从用户发起会话到Agent运行结束的时长，单位为毫秒。 |
| **token数量** | 该会话消耗的token总数量，包括用户输入、运行链路、模型输出等消耗的token数量。 |
| **任务状态** | 响应返回的状态，成功或失败。 |
| **首次响应耗时** | 第一个字符出现的时长，单位毫秒。 |

#### 调测树

在排查和定位问题时，往往需要查看请求的完整调用链路，平台采用可视化方式展示请求响应的完整链路及各节点的执行情况（包括输入、输出、耗时等），帮助开发者快速定位问题和故障。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/YzpIpLRbQkCXtQb2MR3JMQ/zh-cn_image_0000002765286237.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5BA7D20BE4F2B0701AFD55972ADE079AA9B82267111F97122943D64FC01CAAE)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/ucqvsl9YR2CAtDZhEyaizA/zh-cn_image_0000002765446123.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=807B3287743D62D45135E376E80D76946A02442E00202F241CA97A2C6AECC5FD)

**查看请求响应链路**

首先，开发者可以通过树形图查看本次请求的完整响应流程。以上图中的请求为例，本次请求共涉及了5个节点。

**查看请求节点的详细信息**

开发者可以点击任一节点查看该节点的详细信息包括耗时和token消耗等。

**查看请求节点的输入和输出**

当点击任一节点后，输入和输出区域会展示所选节点的输入数据和输出数据。

#### 火焰图

除了通过上述的调测树，也可以通过火焰图直观查看各个流程耗时，点击进度条可查看节点的具体调用情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/J91xfucrTcCCpKFVrQemTw/zh-cn_image_0000002735766664.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=F67F5B425F1762DB331CC4EB30C735E89A810CA76AE738D246B8C75E8D25AA82)

#### 指定对话调试

支持在调试与预览页面打开指定的对话调试详情信息，点击回复内容下方的调试图标即可查看右侧本地调试的内容详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/nrM1O-zkQV6by2TvG7oXuA/zh-cn_image_0000002735606802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C4BE7B1AB89171AE57E668FACFE70D1A6E65950A39DF42217A7FA46EDAC56EE)

#### 使用调试工具场景

|  |  |
| --- | --- |
| **场景** | **调试方法** |
| 工作流 | 当Agent使用工作流时，开发者可以通过调试台查看每次请求响应的工作流节点的输入和输出。 |
| 插件 | 与工作流类似，开发者也可以通过调试台查看每次请求响应中调用的插件运行情况，以及运行出错的插件节点。 |
| 知识库 | 知识库作为Agent配置中重要的信息存储和知识来源，知识库的召回速度和准确性会直接影响回复的准确性。 在调试台中开发者可以查看知识库节点的运行情况。 此外，可以在请求响应运行完毕后，在调试与预览页面中，点击运行完毕选项，然后展开知识库节点，查看召回的内容片段是否正确。 |
| Agent | 多Agents模式下，当Agent配置了子Agent时，开发者可以通过调试台查看每次请求响应中调用的子Agent运行情况，支持查看子Agent中节点的输入和输出。 |
