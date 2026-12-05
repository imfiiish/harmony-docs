---
title: "模型上下文协议（MCP）配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-mcp
fileName: ide-agent-mcp
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 自定义智能体配置"
updated: "2026-11-28 01:33:11"
---
# 模型上下文协议（MCP）配置

#### 功能介绍

从DevEco Studio 6.0.1 Beta1开始，CodeGenie支持配置模型上下文协议（Model Context Protocol，简称MCP）。MCP是一种开放协议，允许大型语言模型（LLMs）访问自定义的工具和服务，可以通过部署MCP Server并将其集成到自定义智能体中来使用。关于 MCP 的更多信息，请参考 [MCP 官方文档](https://modelcontextprotocol.io/introduction)。

从DevEco Studio 6.1.0 Beta2开始，支持在MCP配置界面添加Node (npx) Path和Python (uvx) Path，以及支持从MCP Market添加MCP工具。

#### 使用约束

为保证MCP Server正常启动，需要安装npx和uvx，可在配置MCP工具时在Node (npx) Path和Python (uvx) Path中添加。

- npx：依赖于Node.js，建议使用Node.js的LTS版本。
- uvx：基于Python的快速执行工具，建议安装Python 3.9 以上的版本。

#### 操作步骤

1. 点击界面右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/-Mk8TIDnSquyyQlVnruEIw/zh-cn_image_0000002792862816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF01C4B07021E6A3D6B428408EBA2E04A7FB776748510E9A0880C73C5B77C1B8)按钮，或者点击界面右上方**Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/Qyx3ckZxT9eDuOJySx7eEw/zh-cn_image_0000002792862812.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE106B4A35714662E6F27C43A42DA0355664BC1DDF72E2FB1C753A74A05F85E4)按钮，选择**MCP**，进入配置页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/uucms3-ZRyGBvccJ-JXfmw/zh-cn_image_0000002821822725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=2641A6A2EE641573FCDDBA45610A69C7B6EE96158C79BDCF4047981F241DAB4D)
2. 添加MCP工具。点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/Hcdxkvx2R8iu8pF9uCXjWQ/zh-cn_image_0000002821742717.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=633394BDD0C9F195049F795C43C20B1CFD7081CC87B042C706E09930E4F2B0AF)按钮或**Add Manually**手动添加，点击**MCP Market**或**Add from MCP Market**从MCP Market添加。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/duNVFaCtTviyi-oqWEdEeA/zh-cn_image_0000002821742725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0EC52696AE8B31159C7B0C586DF47F77CED3CE1C95A7BF849733B340EEAF45B)
  - 手动添加：在编辑框中填写MCP工具的配置信息，填写完成后点击Add。
    MCP Server支持三种通信方式：Stdio、Server-Sent Events (SSE) 和Streamable HTTP。
    Stdio方式支持配置cmd、args和env字段，SSE和Streamable HTTP方式支持配置url字段。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/ZuUEFfVYQPWq-wOWpjbOjg/zh-cn_image_0000002821742727.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=53B8B923569F2CC1960DBCB9D9C1AB5451D6D771A72967A04EAFA844354CD4D3)
  - 从MCP Market添加：在搜索框中搜索目标MCP工具，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/hbfxVQM4SN2JUfuW8tKeRw/zh-cn_image_0000002792862820.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A107071B12DFB86D41FF6EB975F5BED648FE72EAFE385CF4B9A8CAA0370650F)按钮添加。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/o8x6TJf_SWi6yyL00T5avg/zh-cn_image_0000002821742719.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C178E6E599BD74B379643C96285663D7B7778B45C32DDE336C199743453030BD)
3. 在**MCP Tools**列表中，展示所有MCP工具信息，包括名称、连接状态、启用状态。同时，将鼠标悬浮在工具上会显示三个操作按钮：刷新、编辑和删除，方便开发者管理工具。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/xf7W-ld7QeK776_3NKtTww/zh-cn_image_0000002793022788.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BA371E3ED83EA47E5C1F85AFE5E82817084548857037314E8B5388EC8C23B25)
  - 名称：MCP工具名称，如time。
  - 连接状态：工具连接状态，包括“成功”、“失败”和“连接中”三种状态。
  - 启用状态：工具是否已启用。
