---
title: "评估器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/evaluation-commission-0000002513135882
fileName: evaluation-commission-0000002513135882
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 小艺罗盘 > 评测"
updated: "2026-11-02 09:09:20"
---
# 评估器

#### 评估器介绍

评估器是用于衡量Agent表现质量的标准化工具。在执行评测任务时，评估器依据Prompt中定义的评分标准，对评估对象的输出进行自动化打分。评分结果以0.0至1.0的浮点数表示，其中1.0表示完全满足评分标准，0.0表示完全不满足评分标准。同时，系统将生成清晰的打分理由，支持结果可解释性。

#### 创建评估器

#### 1、新建评估器

进入小艺开放平台，点击【小艺罗盘】-【评测】-【评估器】-【新建评估器】，填写基本信息后，点击【创建】。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/tMBUBRoPStGfL83Kr7w2JQ/zh-cn_image_0000002733262570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D3940B4715CE3A4FBB26806ECD04B4BD29166B9237CD4723912EFF553A9BE11)

基本信息说明：

| 配置 | 说明 |
| --- | --- |
| 评估器名称 | 自定义的评估器名称。 |
| 评估器描述 | 评估器描述。 |
| 模型选择 | 选择用来评估的模型。 |
| Prompt | 协助模型评测的提示词，支持【选择模板】一键预置提示词。 注意：在Prompt中需明确定义输入、输出及预期输出变量。配置后，相关字段将自动在底部的Variables区域中展示。在后续[评测任务评估器配置](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/evaluation-task-0000002513295812#section588283118019)中，需将评测数据集中的字段与评测对象的实际输出结果进行一一映射，以确保评估器能够准确获取并解析评测数据。 |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/kUxp2-mKQ3KMsJLpdvnIMg/zh-cn_image_0000002733422442.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=48DD26C6EEC0DADD868336F17D103179C78D41D8541023594A1C82437143DAAE)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/MWDWWEUUTbW3bV-AlQKUbg/zh-cn_image_0000002762981961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=08FE21711AE53DECF2A6A861380960E57A5A5F7D192AC4E61AA29CDA01846318)

#### 2、调试评估器

评估器配置完成后，支持调试，验证评估逻辑与打分效果，确保评分标准的合理性。

调试符合预期后，点击保存即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/52NfrD9qT1m3wKMPv63Glg/zh-cn_image_0000002762981963.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=12D822E8392A4799F0A70AEEE7C75425E3C69D627763DAECE767F99E94300F3C)
