---
title: "常用操作"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-tool-window-common-0000002526354941
fileName: pgd-tool-window-common-0000002526354941
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD辅助工具操作指导 > Relationship Window（底层结构可视化工具）"
updated: "2026-10-26 08:59:14"
---
# 常用操作

#### 单次打开所有关系窗口

您可以在顶部菜单栏选择“Window > PGD > Relationship > 所有关系窗口”，同时打开System、Component、Entity三个窗口，并按左中右的顺序自动完成布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/Nkma_V8cQmSRxdU9_94JMA/zh-cn_image_0000002497371212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=26DC206E6CE0200AD75E964CDCF605E0C5A0D4831B5C42E5A9719714011F955D)

若仅打开一个关系窗口，您可以在顶部菜单栏选择“Window > PGD > Relationship > System窗口/Component窗口/Entity窗口”，打开对应关系窗口。

#### 切换World

每个窗口可切换World维度进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/POlOtQ7uTS6oeLljpEHd5A/zh-cn_image_0000002529090565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9E5ACEC590602651164C41089BC9C8D26A1CFD225625579593FEACA37245D4A)

#### 跳转代码

在System或Component列表项中，点击名称右侧的“跳转代码”，IDE将直接打开对应的C#脚本文件。

当前项目已定义的C#脚本均能进行正常跳转。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/_ipdC4I3SMCg2bQ8zAktwA/zh-cn_image_0000002529439411.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=B843ECD0CAA60E32D1C21A78BAA37006D17F1B8CDDE5CBD31C2746BD8CC3E3D4)

#### 折叠/展开

所有详情面板均采用折叠式设计，点击具体行可展开查看深层数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/xHso5Mb3RbyTKDgbEylvUQ/zh-cn_image_0000002529091787.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=B98AA1E4407B839C1392D6BD4EE215D80F102836D3F5C6D2DD75013231455134)

#### 自动刷新

窗口会以固定频率（默认 0.5秒）拉取底层World的最新数据。

该频率可在窗口右上角“刷新间隔”处进行设置，最小可设置为0.1秒，窗口间的设置互不影响。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/MlG_-xlSS1SEuI-mJXbGsw/zh-cn_image_0000002497212434.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=01014AFB020CA8365A51324069086C28530E586DDAF9D994DBD98510D58A2ECC)

#### 查看Entity详情

在Entity列表项中（System/Component窗口的相关实体项&Entity窗口），点击Entity右侧的“跳转详情”按钮，即可实时地查看Entity的详细属性值。

当前属性的值展示只支持格式为值类型或字符串类型的变量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/piKvH568SxuZyMOn9eDZNg/zh-cn_image_0000002497212534.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABE0A18D4ECF6D8936FBA8159FE81AAD78C1A8A3ABEE858A3D741D947D59536B)
