---
title: "运维态高效处理GPU内核泄漏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-handling-gpu-kernel-leaks
fileName: bpta-handling-gpu-kernel-leaks
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性分析 > 运维态稳定性分析 > 资源泄漏类问题分析"
updated: "2026-11-30 08:04:26"
---
# 运维态高效处理GPU内核泄漏

#### 概述

GPU内核泄漏是常见的泄漏类型，也是应用稳定性优化的重点方向。本文档主要介绍在运维态下通过应用质量管理（APMS）（[业务介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-introduction-0000002236333914)）进行GPU内核泄漏的监控、分析、定位与修复的完整处理方法。

#### 运维态GPU内核泄漏分析流程

#### 标准化排查流程

**整体流程图**

整体排查流程如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/UgdlPA4OQruXD9e-RvQyag/zh-cn_image_0000002671626374.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F71070383F859101B0E366A287B0B800F671330D3357E794AB736DB358E9720A)

**排查步骤**

1. 创建灰度任务：在端侧集成应用灰度采集功能，通过云端平台发布应用灰度任务，圈选设备开启故障日志精准采集。
2. APMS 故障预警：在APMS平台配置内核泄漏监控告警规则，设置监控时段、频率和触发条件。
3. 问题查看与聚类：通过APMS故障指标、APMS故障分析页面，可筛选GPU内核泄漏的问题，查看泄漏趋势图与TOP问题列表。
4. 根因定位与分析：通过分析故障模块、发生次数、影响设备数与最大泄漏数等关键信息，定位高优先级问题。查看问题详情，通过证据链与现场数据，深入分析泄漏原因。
5. 修复建议验证与闭环：根据修复建议优化代码，并验证修复效果，形成闭环。

具体排查操作步骤可参考：[APMS平台GPU内核泄漏问题分析案例](#section9116152181116)。

#### 指标监控与关键信息提取

**查找内核泄漏关键问题**

进入故障分析页面，单击资源泄漏，在泄漏类型处选择MEMORY_LEAK/GPU_LEAK，单击查询后再单击TOP问题即可查看GPU_LEAK类型的问题数据。开发者可选择问题状态为未解决或者处理中的问题进行处理。同时，开发者应关注如下指标，进一步分析问题。关键指标说明如下：

- 故障模块：发生GPU内核泄漏的模块或组件，用于定位问题范围
- 发生次数（占比）：GPU内核泄漏发生的次数及占比，帮助判断问题出现的概率
- 影响设备数（占比）：受影响的设备数量及占比，评估设备层面的影响
- 最大泄漏数：GPU内核泄漏的内存大小

如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/zryys4KqT2Weosx4J6zt3g/zh-cn_image_0000002701226099.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB5BE365AB3F35E41155577CA71ECE62F3D80DF9238ECE742874CB6C0210A0C9)

TOP问题列表根据最大泄漏数进行排序，开发者可单击查看按钮进入故障详情页查看问题的详细信息，进一步分析问题。

**提取故障详情页关键信息**

进入故障详情页后，需要重点关注问题详情页的以下信息：

- 泄漏趋势图表
  进入问题详情页后，单击下钻分析可设置筛选条件查看当前根因的GPU内核泄漏在不同时间、不同版本、不同设备维度的发生频率。例如，某次版本更新后该类泄漏量激增，可以提示新引入的问题。如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/T4U8t7x2TL2ermDvybrJ_w/zh-cn_image_0000002701346199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=7629D10AA86F97FF8F4DCA09AFCFCE748C868B430BFEA88E5008CA329484EE66)
- 分析报告
  分析报告包括设备信息、系统版本、应用版本、ROM版本、前后台状态等，帮助开发者判断GPU内核泄漏发生的具体环境。如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/FnAZEskKRmSHE0Jh0TNhpg/zh-cn_image_0000002671466522.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=315AD4F572E63C601486964B309DDB47F54706DC794C9F924C256D0D0E1008F9)
- 证据链
  开发者可以通过单击证据链查看主泄漏堆块、主泄漏方法以及分配栈信息，其中疑似泄漏点会高亮标注，帮助快速定位泄漏信息。如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/_azOV6dCRuaGUMmhDExVRA/zh-cn_image_0000002671626376.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4C69BCAF915A231D1DAB4C5C96260177C52F185082E5694F617635E9E6B2068)
- 现场数据
  单击现场数据可查看GPU内核泄漏的具体泄漏类型、图片大小、图片数据量以及总泄漏大小。开发者可结合证据链中的堆栈信息，对比图片数据分析泄漏原因，从而定位具体泄漏位置。如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/H21CJrA1Tdqz76ApI4-d5A/zh-cn_image_0000002701226101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5A1780083AB1D684B7343DF19AA2AB78F93082D45B8FD1740BF9E0C9FAD95BC)
- 采样栈还原堆栈
  通过上传.map或.so符号表文件，可将混淆后的堆栈地址还原为可读的代码行号与函数名。如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/B-UmY0vnS4enFQq0G9hPCA/zh-cn_image_0000002701346201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D754BC807202604BABA84FADB557BF30355BC950692F935FAB49ED3D4D19319)

#### APMS平台GPU内核泄漏问题分析案例

#### 创建灰度任务

应用灰度特性是一种运维态功能，用于精准采集故障日志。开发者在端侧集成[应用灰度采集介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hiretrieval-intro)功能后，该应用可参与应用灰度活动。通过云端平台进行[灰度采集](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-gray-scale-collect-0000002619401669)，可圈选部分设备开启故障日志精准采集，帮助开发者快速定位故障。

#### APMS 故障预警

1. 配置告警规则

在故障预警平台的告警规则页面创建告警。根据实际业务情况，选择合适的监控时段、监控频率、告警触发条件等。平台将GPU_LEAK归属到MEMORY_LEAK，因此开发者在配置告警规则时指标类型需要选择MEMORY_LEAK。配置完告警规则后，平台才会触发告警。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/Fje-Le8uSsGONoY6N8HWbw/zh-cn_image_0000002671466524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B6CCE17DF542920B0D82930F0B28F6808894D80619A1CB7CEB653AA07EA7423)

1. 查看告警

配置告警规则后，当应用触发MEMORY_LEAK事件后设备会进行上报故障信息。APMS平台会开始收集后台数据，当满足告警触发条件后，会触发预警。收到预警后，单击查看可进入故障指标页面。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/gvwSghAiTuueNrqfqXp9LA/zh-cn_image_0000002671626378.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B87828EA06DE7B553F24F68AC409CEA3934CA8663CED1866D64A505963EA7039)

1. 查看故障数据

查看故障数据的方式有两种，分别是通过故障指标页查看故障数据和通过故障分析页查看故障数据。

- 通过故障指标页查看故障数据
  故障指标页面包含了趋势分析、维度分布和TOP问题列表。开发者可以在界面选择GPU_LEAK泄漏类型并设置筛选条件，以过滤出GPU内核泄漏数据，从而进行个性化分析。TOP问题列表根据最大泄漏数进行排序，开发者可结合问题状态筛选需要优先处理的问题。如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/F5zjFt_NT_ytvQLXpxu4eA/zh-cn_image_0000002701226103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=179E8D144BAF20B67F2EE2E4836F52B89F45FDA08E23C6A3115D65422676E5B2)
- 通过故障分析页查看故障数据
  开发者也可以直接单击故障分析页面，经过条件筛选后可查看具体的TOP问题列表。如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/8EAvY8QPQTWyG3nIdAmGnA/zh-cn_image_0000002701346203.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=42700AC3AEF4562587B2D0DD50687488914D1E0AC7C02CF8048949DA6B5B13DE)

#### 问题查看与聚类

**聚类规则说明**

相同特征ID：平台会将GPU内核泄漏的数据根据相同故障模块聚合成一条记录，生成问题特征ID。

**TOP问题查看**

筛选GPU内核泄漏问题范围：在界面可以设置不同的筛选条件对GPU内核泄漏问题进行个性化分析。筛选条件设置完成后单击“查询”，即可查看指定时间范围和条件下的三类指标数据的变化趋势，包括泄漏率、泄漏次数、泄漏设备数。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/rMILM5ftTyWaeaGYr1B7Mg/zh-cn_image_0000002671466528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6C90F2A0E60ABD8FDA596F0A1CB919FE44433846ABB24AD7937829A295C979E)

**TOP根因聚类**

完成筛选后，开发者可进一步查看TOP问题列表，在问题列表中，每个问题都是同一类问题的汇总。APMS平台会将具有相同特征ID的问题聚合成一个，并按照发生次数进行排序，开发者可高优先级处理TOP问题。单击“查看”进入问题详情页，进一步查看问题详情。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/zzpQbui6SlqaFlNoeKu1IQ/zh-cn_image_0000002671626380.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B77D38AFCD3C89171919375DBB25C4241C5687527A9D8D0BA71480DA4E580B2)

#### 根因定位与分析

单击资源泄漏信息详情列表某个问题进入详情页后，开发者可按照如下步骤定位问题根因。

**基础定位信息分析**

1. 查看问题概要：问题概要会展示问题的核心身份信息，包括问题特征ID、故障原因、故障模块，帮助开发者快速判断GPU内核泄漏的基本属性。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/bNCM2ESVTQqv6-vQ0GD_Tg/zh-cn_image_0000002701226107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=93D25596DA8C25F37DACB5539E8FADC35AED79C01066304A6984A0BACBFA704E)

1. 查看分析报告：分析报告会提供问题发生时的完整上下文，包括环境信息（设备型号、系统版本、ROM版本、前后台状态等）、堆栈信息、日志文件，并基于分析结果给出修复建议，辅助开发者高效完成问题排查与闭环。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/GWhJdN40R7-xOBfK8CmOUQ/zh-cn_image_0000002701346205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=110DDB6F55763555B8D35CD4D012417D56755080B825407570CB550B9ED4D746)

1. 查看故障详情：开发者可根据平台给出的修复建议定位代码问题，完成问题修复。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/4C3LvYrBSAW1OhuvltFBNA/zh-cn_image_0000002671466530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEB30E73BD8799CBC016F81CCF4C20D707522D533E9A1580617D5392D7A1684D)

1. 查看证据链：开发者可以通过证据链查看主泄漏堆块、主泄漏方法以及分配栈信息，其中疑似泄漏点会高亮标注。开发者可结合分配栈中的方法信息定位到业务代码中的泄漏处。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/ul4pCucwQzuV1sujM8QL9Q/zh-cn_image_0000002671626382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C02E17E440C86F1C7C175883CBF700B253770A07BE7DCE65432943EE4FA2C79)

1. 查看现场数据：现场数据展示了GPU内核泄漏的具体泄漏类型、图片大小、图片数据量以及总泄漏大小。开发者可结合证据链中的堆栈信息，对比图片数据分析泄漏原因，从而定位具体泄漏位置。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/Yxq8MO8hQZSKePN-pPdFaw/zh-cn_image_0000002701226109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F023E5E55D4E8D34D7BFE252523116007D001094F0897396AC4AFC6AACD45DE8)

1. 查看采样栈信息：通过上传SourceMap或.so符号表文件，可将混淆后的堆栈地址还原为可读的代码行号与函数名。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/jeCtDKsYQpGum4h7epKobA/zh-cn_image_0000002701346207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A7343C6972158405B15FA2BCDCF945DACEA46A3B14291531A2D21A126212B5B)

**下钻分析**

下钻分析的核心逻辑是从一个汇总的指标或表象问题出发，将其拆分成多个组成部分。然后筛选出最关键的线索继续向下拆分，不断重复这个过程，直到定位到具体的根因。平台会根据故障特征ID进行聚类并筛选TOP应用版本、系统版本以及设备型号。开发者可根据此重点关注问题高发的版本及设备，更精确地定位问题。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/MCZdqAkYQX6dO42XYGMlUg/zh-cn_image_0000002671466532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DC9D9C119693EAC423D351A8A810B378039661A14A8164E8190C75A6E333845)

#### 修复建议验证与闭环

**修复建议**

故障详情页面会给到修复建议，开发者可以通过给出的建议优化代码。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/YmcnLgVrTM-jPqiBxOB0EA/zh-cn_image_0000002671626384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=A840B6B5229AE9E71ACA75FC8FEB75079E02BA9F4D86B9F3C792021E52831E42)

**修复建议与闭环**

1. 修改问题之后，可以在分析页面的问题列表中，将对应的问题处标记已修改，并关注新版本的GPU内核泄漏数据。
2. 应用发布后，可在故障分析页面筛选新版本数据和旧版本数据，对比修复前后的泄漏率，确认修复是否有效。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/-2S0QQnsSz-Dl2SvHY94PQ/zh-cn_image_0000002701226111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED8714D97E727E2D60FBDC95A8F3567D08ACF79FDE30EEB1BA9A26D1D7FFBB18)

#### 基于Operation Analyzer平台分析

Operation Analyzer平台是指DevEco Studio的Operation Analyzer插件。在DevEco Studio上可以通过此插件查看到应用对应的故障数据，数据和APMS平台上一致。

**Operation Analyzer平台入口**

打开DevEco Studio后，在左侧可看到Operation Analyzer图标，单击后选择应用，再单击资源泄漏，查看GPU_LEAK类型的数据。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/BQFXrVYgQC-ccxv12f0IgQ/zh-cn_image_0000002701346209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=89D84F48A0D1163E305B6011C646614089CDC8BEF953A6A34D6BF73CF1C6CC88)

如果左侧没有出现Operation Analyzer平台图标，也可通过上方导航栏的视图窗口进入。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/h1O00XAuRYGsi5Fib8FTFw/zh-cn_image_0000002671466534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A720F37F54FA1F0CE88F0BE95D816405570B38320BBADC6B5EE509B2A5D25D3)

**问题分析**

- Operation Analyzer平台问题查看

开发者可自定义筛选条件，筛选需要查看的问题，单击TOP Issues，选择下方类型为GPU_LEAK的数据，单击即可查看当前GPU内核泄漏问题的详细信息。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/f0AMsETpQVm06_2wvfYUzA/zh-cn_image_0000002671626386.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=602971C13086DE7670DF8E808CDFEC542EE0313BD2BEF413AA26291151BE5649)

平台的问题详情页同APMS平台功能相同，开发者可参考修复建议进行修复。如果修复建议不能支撑解决，可进一步查看证据链、现场数据进行具体分析。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/8tSJkvOlR2G9_u1KKrfOYQ/zh-cn_image_0000002701226115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=65DD8C8603E8926425409CC8F52831AA687706E48B99BA7674FC675115006261)

开发者也可以查看问题分布图表，定位问题高发的应用版本、设备型号与系统版本，辅助进一步分析。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/0jliLvdyQ4ij_eD74_Mo1Q/zh-cn_image_0000002701346211.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=540022695F158E4BD64F68A663050A7A3D86B44960A38D4F38437C6D86EF5A32)

- Operation Analyzer关联离线符号表

Operation Analyzer平台提供了堆栈还原的能力，可以通过上传符号表（.so/.map/.json文件）完成堆栈还原，辅助分析问题。

选择本地符号表，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/2WKAPswIQcyprCYXFepqDg/zh-cn_image_0000002671466538.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE5546B38CDF1CAEA56BE7269DDA0F6D208B19757E7E7F06E7783F43C4A46B11)

完成堆栈还原，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/LYwZno0IRcmcWlAT2zyQbg/zh-cn_image_0000002671626390.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B42C9E9258850D7870C78E5311039264F7DC88E17A5BC792B0E659F2561DA6D4)

- Operation Analyzer关联代码

堆栈还原后，Operation Analyzer平台可将故障处与项目代码相关联，单击故障处可跳转到对应源码中，可辅助开发者更高效地定位问题。

关联项目代码，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/Y2zvpFPlRyik6-WBKTVP9g/zh-cn_image_0000002701226117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AFBE27596DF9731116F47AA75BFCCC0397455E1ECE736EF1A0F036F65445405)

关联效果确认，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/wLJMdlDURdGdVBrxqNGanA/zh-cn_image_0000002701346213.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8EFC553936EC63B20892DD7FA92FA7FDB59ADBFEAEB0A73C82CD9841F4038C9)

**问题修复**

Operation Analyzer平台会给出故障分析与修复建议，开发者可根据修复建议修复问题代码。如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/SmU-043dQtK-ck2ZhFpOIA/zh-cn_image_0000002671466544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=1559BAA2EA73B171F5509E84A5677F09E096DF7A0D377009F7FC119D88904080)
