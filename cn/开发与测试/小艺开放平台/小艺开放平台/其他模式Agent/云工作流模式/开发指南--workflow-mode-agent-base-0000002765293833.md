---
title: "开发指南"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/workflow-mode-agent-base-0000002765293833
fileName: workflow-mode-agent-base-0000002765293833
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 其他模式Agent > 云工作流模式"
updated: "2026-11-02 09:09:08"
---
# 开发指南

#### 什么是云工作流模式

云工作流模式是一种基于**可视化流程编排**构建Agent的方式。

你可以将一个完整任务拆解为多个步骤，再通过工作流节点按照预设顺序连接起来。例如，一个任务可以依次经过用户输入、信息查询、条件判断、大模型处理和结果输出等环节，最终形成一条完整的执行链路。

小艺开放平台提供可视化工作流画布，你可以通过添加和连接节点完成流程编排，并在画布中查看任务的执行顺序和数据流转过程。

与主要依靠大模型自主理解和决策的单Agent模式相比，云工作流模式更强调**流程的确定性和可控性**。哪些步骤先执行、数据传递到哪里、满足什么条件进入哪个分支，都可以在工作流中明确配置。

简单来说：

- 单Agent模式：告诉Agent“要做什么”，由大模型自主判断如何完成。
- 云工作流模式：不仅告诉Agent“要做什么”，还可以提前编排好“具体怎么做”。

因此，当一个任务已经有比较清晰的处理流程时，就可以考虑使用云工作流模式。

#### 何时创建

如果你的业务不是简单的一问一答，而是需要按照明确的步骤完成一系列操作，云工作流模式会更加合适。

以下场景尤其适合使用云工作流模式：

**多步骤任务处理**

一个用户请求需要经过多个连续步骤才能完成。

例如：

用户提交一段文本 → 提取关键信息 → 查询相关数据 → 大模型生成结果 → 返回给用户。

通过工作流，可以明确每一步的执行顺序以及上下游数据关系。

**条件分支处理**

不同用户输入需要进入不同的处理流程。

例如，在客服场景中，可以先识别用户问题属于“产品咨询”“售后服务”还是“其他问题”，再进入对应的处理分支。

工作流可以通过意图分类、选择器等节点实现不同流程之间的分流。

**多种能力组合**

一个任务需要组合大模型、插件、知识库或其他工作流共同完成。

例如，可以先调用插件获取实时信息，再将结果交给大模型总结，最后按照指定格式返回给用户。

**对执行过程有明确要求**

如果业务希望每次任务都按照相对固定的步骤执行，而不是完全交给大模型自主决定，使用工作流可以让执行过程更加清晰、可控，也更方便定位具体节点的问题。

如果业务主要是开放式对话、内容创作或由大模型自主判断工具调用时机，可以优先考虑**单Agent模式**；如果已有独立运行的第三方Agent，希望直接接入小艺，可以根据部署位置选择**端A2A模式**或**云A2A模式**。

#### 创建步骤

创建一个云工作流模式Agent，主要包括**创建云工作流模式Agent、创建工作流、编排工作流、试运行工作流、调试Agent和上架**几个步骤。

**步骤一：创建云工作流模式Agent**

登录小艺开放平台，进入Agent创建页面，选择**云工作流模式**。

进入配置页面后，为Agent设置名称、头像、描述及期望应用的智慧场景等基础信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/dQN7YvqyTcq5tD_hB00Mtw/zh-cn_image_0000002743410728.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8A86A9B672723A8B74BC14022622A6B566EC1E176E1C8D97A0DC219FD43CDC8)

**步骤二：创建工作流**

基础信息配置完成后，为Agent准备需要执行的工作流。

如果还没有可用的工作流，可以新建一个工作流。设置工作流名称、分类和描述后，即可进入工作流编辑画布。

新建工作流默认包含**开始节点**和**结束节点**。开始节点负责接收用户输入，结束节点负责将工作流处理结果返回给用户。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/lttBKFlvRoGA8PnCI0PPZQ/zh-cn_image_0000002743406030.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF2D61693CA41A956C41B7496F3C25E94C20DCEB4A4484F65EB59FE51442BF4D)

如果已经创建并上架了符合当前业务需求的工作流，也可以直接选择已有工作流，无需重复创建。

**步骤三：编排工作流**

进入工作流编辑画布后，根据实际业务流程添加节点，并按照任务执行顺序将节点连接起来。

编排过程中，需要重点完成以下配置：

1. 添加业务需要的节点。
2. 按照执行顺序连接节点。
3. 配置节点的输入和输出参数。
4. 设置上下游节点之间的参数引用关系。
5. 配置结束节点的返回内容。

平台提供大模型、插件、知识库、意图分类、选择器、文本处理、提问器等多种节点，可以根据业务需求灵活组合。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/8-EsV77jS16NG4P4wLgcwQ/zh-cn_image_0000002765294717.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=29E236A1FFEF2D3310980268481B69162D66C8DE47ED3D5D80FEBEC8936B57C8)

有关不同节点的功能和详细配置方法，请参见**工作流节点说明**。

**步骤四：试运行并上架工作流**

完成工作流编排后，先通过**试运行**验证工作流能否按照预期执行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/5rH1qgyfRUq7wkMPnVZy0g/zh-cn_image_0000002735775284.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA5C459D3191ECC5F19218B23A3F65F5B5E7F5CA5A18DA4BE01D7DF687D7B59E)

试运行过程中，可以查看各节点的执行状态、输入输出数据及调测信息。如果某个节点执行异常，可以根据调测结果返回对应节点调整配置。

确认整个工作流运行正常后，单击**上架**。工作流完成上架后，才能正式用于云工作流模式Agent。

**步骤五：关联工作流并调试Agent**

工作流上架完成后，返回Agent配置页面，将已经上架的工作流添加到当前Agent。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/ooVDgTLGR4mcm_XrrtshDQ/zh-cn_image_0000002735935162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE302524ADC066A962598C05DA4843856C7F461A9ECA4AAC6FD15F315ED12F29)

配置完成后，可以在页面右侧的调试与预览区域输入测试问题，验证Agent的实际运行效果。

调试时，可以重点检查：

- 用户输入是否正确传递到工作流。
- 工作流是否按照预期顺序执行。
- 各节点之间的数据传递是否正确。
- 插件、大模型、知识库等能力是否正常调用。
- 最终返回内容是否符合业务预期。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/GABvgVl7QgGzDcPViVY2Qg/zh-cn_image_0000002772933099.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B04E4543CF09ABD2BF2FE3A0DB6AD238B73B3D4BF55C27C182C62834126008B)

如果效果不符合预期，可以返回工作流或Agent配置页面继续调整，再重新进行测试。确认整体效果符合预期后，即可按照页面提示完成Agent配置，并提交上架审核。

至此，一个由工作流驱动的Agent就搭建完成了。之后，你还可以继续增加条件分支、插件、知识库或子工作流，把一条简单的执行链逐步扩展成更完整的业务流程。

#### 工作流模式账号绑定

账号绑定设置：

Client ID：同A2A模式Client ID说明。

账号授权服务设置：

API URL：用户在Agent里绑定账号时，调此地址获取会话凭证。

认证信息：认证方式可参考[创建插件](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/create-plugin-0000002733287128)认证方式部分。

- AK/SK认证：使用预共享密钥认证方式。
- Header：使用HTTP请求Header域传递参数方式认证。
- Query：使用Query传递参数方式认证。该认证方式可能存在安全风险，建议使用其他认证方式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/eoawHBm6TEyHMi0UlGnJ9A/zh-cn_image_0000002759952056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D837D5D459D95D7972252C409DD88B21103CA89A494AF49BF016C66EDAA57CF)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/RTJzuX-1S7-x6-8HT4fzqQ/zh-cn_image_0000002759792152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD477F25B2A3EEA1DA5D258B0C6EE67D5721AC81D892B4A18F4D588F3328595B)

配置完成后，Agent将自动关联系统变量：agent_login_session_id。agent_login_session_id将获取用户登录成功后开发者返回的用户登录凭证唯一ID（授权接口响应中的agentLoginSessionId）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/H9RNA42PSfGJ5jxV2wp3EA/zh-cn_image_0000002789191015.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=33F6A75933D75F360C06A2D4B5E92ED1060CBDA31F6AD2B5F154DF5928CCFA5C)

流程：

- 当用户在手机端发起账号授权/解授权请求时，调用账号绑定配置中的API URL获取登录凭证，接口实现请参考授权登录/解授权。
- 正常会话时，执行Agent关联的工作流，工作流配置中对接开发者接口节点（如云插件）引用系统变量agent_login_session_id，会话时，开发者根据此字段判断用户登录状态。
