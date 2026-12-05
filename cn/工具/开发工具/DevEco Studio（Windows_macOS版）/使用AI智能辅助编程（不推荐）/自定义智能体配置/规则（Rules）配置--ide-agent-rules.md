---
title: "规则（Rules）配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-rules
fileName: ide-agent-rules
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 自定义智能体配置"
updated: "2026-11-28 01:33:21"
---
# 规则（Rules）配置

从DevEco Studio 6.0.2 Beta1开始，CodeGenie支持用户配置规则（Rules）。在自定义智能体模型下，智能问答时可生成更加符合Rules规范的代码。规则包括全局级别规则（Global Rules）和工程级别规则（Project Rules）。

- Global Rules：支持开发者自行导入规则文件（Custom rule），或使用默认规则（Default rule），或不使用规则（No rules）；规则与用户绑定，对当前用户下所有工程生效；支持添加多个自定义规则，添加后可选择是否生效。
- Project Rules：需开发者自行导入或创建规则；规则仅对当前工程有效；仅支持添加一个自定义规则，添加后即生效。

- 规则文件：扩展名为.md的Markdown文件，.md文件中仅二级标题及以下的规则内容生效。
- 默认规则（Default rule）需联网使用，无网络或网络故障时用户可选择Custom rule或No rules。

#### Global Rules配置

1. 点击界面右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/WLlAxkNXQ9SH4nXvz9WXjg/zh-cn_image_0000002821742517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=E82E02C36EC6E331309E54B80C81EE7CA11F5AF5CC670BD0375658B111D870E7)按钮，或者点击界面右上方**Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/d7F_V_UcTMuykfXgaYgsZQ/zh-cn_image_0000002821822513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF8DAABC95824D4D05EBD0B5B42DD62FD24B0C4260A4BB3EA1C60CE24E3FCDBD)按钮，选择**Rules**，进入配置页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/w-Hf_sZKSF-UkSLNmF0tmg/zh-cn_image_0000002821742503.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=804CAB5483FBB29059D2801A68395AEAF91B55AD086D5597A7B9FCE8EDFDEC79)
2. 选择规则长度限制，包括**Quality first**、**Token efficiency first**，默认为Token efficiency first。DevEco Studio 6.1.0 Beta2版本新增。
  - Quality first：生成代码时遵循更多规则，帮助AI获取更准确答复。
  - Token efficiency first：生成代码时优先考虑Token长度，节省Token数量。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/oZxmA01kTl6DzNMZbwip2Q/zh-cn_image_0000002792862608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=76C55A20273E90F3B7B43EC02068D814A3D23BF272090263F142ACDECF1B2694)
3. 以有网络环境为例，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/kTHbDEXdQXOYyzV3nPxBvA/zh-cn_image_0000002821822505.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0682445E614BF101AF933A7DD28386AACEA353B0120D250C4CF8E0B3194E83B7)图标导入规则文件。无网络时操作界面可能存在差异，以实际为准。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/A0BI4BXDQM-0tLE9udixWQ/zh-cn_image_0000002792862592.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E6699E4431D4805B6B4B7DA920DFCD3A237E1E2C899C666826E052D5D4C5ED1)
4. 选择和管理规则文件。Global Rules列表全量展示了默认规则（Default rule）、自定义规则（Custom rule）和无规则（No rules），当前仅支持选择其中一个规则。若选择No rules，则全局规则不生效。
  - 将鼠标悬停在默认规则上，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/WP8AVDGaRe6Z0oFo3f5Fvg/zh-cn_image_0000002793022566.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2CAF60185D9559783B120E1ECB08806ECB223C43E8F9782C32610DF0E51EAF3)编辑图标，开发者可查看具体规则内容。
  - 将鼠标悬停在自定义规则上，会出现编辑和删除按钮，方便开发者管理自定义规则。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/DahQsHMPTYCCqzlv7v7CQQ/zh-cn_image_0000002821822507.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7BB053C6CBE77E1F06767D3A0535A2644FA7AB61CE773988DEF0C5562469837)

#### Project Rules配置

1. 点击界面右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/mhGUpCLoT0u_lTpn4Ee27Q/zh-cn_image_0000002793022572.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CEDCC6A6937A4E77969A407BECE7CFAB2F33674D92C710E8E4A0659A1DCEB06)按钮，或者点击界面右上方**Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/ijcNfSkwSpGxWxSqDcpCLw/zh-cn_image_0000002792862594.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F6627A2EB48A3FB2465263E407E0DC3566A0F78F517115250F55AB38BD952F6)按钮，选择**Rules**，进入配置页面。
2. 创建或导入Rule文件。
  - 创建Rule文件方法：点击Create Rule，工程目录中会新增/.codegenie/project_rule.md文件，在project_rule.md文件中输入规则内容。
  - 导入Rule文件方法：点击Import Rule，工程目录中会新增/.codegenie/project_rule.md文件，project_rule.md文件内容即为导入的规则文件内容。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/3GHv0lP0Tiy0CRlx07VPJQ/zh-cn_image_0000002821742505.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=57AEB953ACF9B45A0C3A3F2415A04FF7DE6EDF2DA03BBBFF996D0E53C4DC2DC1)
3. 管理规则文件。将鼠标悬停在工程文件上，会出现编辑和删除按钮，方便开发者管理工程规则文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/8opkQxkkRk21_5o0DgtWPQ/zh-cn_image_0000002793022570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=A81EA15C72EF7B3BE695650B2609F636EE092383A7327B81400EADF2E1154196)
