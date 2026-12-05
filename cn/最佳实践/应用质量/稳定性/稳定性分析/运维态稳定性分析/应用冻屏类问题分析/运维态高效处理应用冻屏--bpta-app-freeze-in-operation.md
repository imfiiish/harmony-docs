---
title: "运维态高效处理应用冻屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-app-freeze-in-operation
fileName: bpta-app-freeze-in-operation
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性分析 > 运维态稳定性分析 > 应用冻屏类问题分析"
updated: "2026-11-30 08:03:54"
---
# 运维态高效处理应用冻屏

#### 概述

应用冻屏是应用性能优化的重要问题，本文介绍在运维态下如何通过应用质量管理（APMS）平台（[业务介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-introduction-0000002236333914)）对应用冻屏事件进行标准化排查、分析、定位和修复的闭环流程。

#### 运维态应用冻屏分析流程

#### 标准化排查流程

排查流程如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/F2e6iJNsRguBAc82Yp1vsg/zh-cn_image_0000002644931542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8661CDE0A709C635E9BE6A104CB9838532B9E550A8CB88F1BB2F40844D1D7C03)

**排查步骤**

1. 在APMS平台配置应用冻屏监控告警规则，设置监控时段、频率和触发条件。
2. 通过APMS故障指标、APMS故障分析页面，可筛选冻屏类型问题，查看冻屏趋势、TOP问题列表与TOP耗时函数。
3. 分析故障模块、发生次数、影响设备数等关键信息，定位高优问题。查看问题详情，通过AI分析、证据链、现场数据、采样栈数据，深入分析冻屏原因。
4. 根据修复建议优化代码，并验证修复效果，形成闭环。

#### 指标监控与关键信息提取

**1、应用冻屏监控信息详情**

在故障分析页面中，开发者可查看应用的TOP问题列表，结合业务对问题进行描述，标记优先级与问题状态，优先处理未修复的高优先级问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/n5Nluy0ASuGWp5Wjq1tZyQ/zh-cn_image_0000002675091251.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE55790EA60095A8CC2B7F05350DD026434C5E487D0C6242745FEA5D4A659617)

页面也展示应用的TOP耗时函数，开发者可重点关注问题高发的函数并结合业务优先级进行修改优化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/zk5agqhDRnO2l0wFmpUQLQ/zh-cn_image_0000002675011409.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB5AB884FE1125A47D1A250A503D29E3D365CC920D5549FC8F8CC3070CB195B)

**2、关键指标说明**

- 故障模块：发生冻屏的模块或组件，用于定位问题范围。
- 发生次数（占比）：冻屏问题发生的频率，帮助判断问题严重程度。
- 影响设备数（占比）：受影响的设备数量，评估问题影响面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/FE6cj1COTISWFXgcc0Xe5w/zh-cn_image_0000002645091456.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=733AC94E56075B4F3BC9EFA6CC2F456ED534E927EA720B6C85DE7C0D752E1FEA)

**3、关键信息提取**

开发者在分析冻屏问题时，需要重点关注问题详情页的以下信息：

- 冻屏趋势图表
  在问题详情页下钻分析可设置筛选条件，查看冻屏在不同时间、不同版本、不同设备维度的发生频率。例如，某次版本更新后该类冻屏量激增，通常表明新引入的问题。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/-VsoYl5CRaehFj98fC1opA/zh-cn_image_0000002644931544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F192D541EAFC2FB35F76C1034B1B499A0E5F707E0C3A6C57EBB614D6A0B18806)
- 环境上下文
  包括设备信息、系统版本、应用版本、前后台状态等，帮助判断冻屏发生的具体环境。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/ngEcU_hvQjufGezATbdhJw/zh-cn_image_0000002675091253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=38F018449665DFBB669FBDC36BE8E5755AC1EA1B94E3A8176C3D0D80FF98593F)
- 证据链
  证据链可查看堆栈信息，问题堆栈会有红色高亮显示，可查看问题发生的业务代码位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/KXt4IFeXRDSKqmYMXZa5Xw/zh-cn_image_0000002675011411.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=17861A4274710F6FFCBD4440DE2928D45162D34DC03A3EC63B49BCF85731EFD1)

#### APMS平台应用冻屏问题分析案例

#### APMS故障预警

可以在故障预警平台的告警规则页面创建告警。根据实际的业务情况，选择合适监控时段、监控频率、告警触发条件等，应用冻屏的指标类型是属于APP_FREEZE。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/ekkzY8_XTs22IG3j0qnKfw/zh-cn_image_0000002645091458.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CDB45BF8F9DB83303E8AE330CF5F4F1E1266FA3CAC79FFD1A325CAD1639026D)

配置告警规则后，当应用触发冻屏事件，设备会上报故障信息。系统会开始收集后台数据，当满足告警触发条件后，会触发预警。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/6VeR-oUDSm-HXBg8gE2gSQ/zh-cn_image_0000002644931546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=003F8E08E2D95BB358672BD05C84FCE867319993B90963388525FC40D398E684)

收到预警后，可以点击查看进入故障指标页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/V05LtS-uTpiZUMP7L-476g/zh-cn_image_0000002675091255.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D43B5467E7CBA173E4E13DDF492702E16FAB3683D2EA33F425CFECD7E379306)

页面包含趋势分析、维度分布和问题列表。开发者可在界面上设置不同的筛选条件，对冻屏问题进行个性化分析。点击TOP问题列表中的“查看”，可进入详情页查看问题详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/u-yxQ_6tTUyzBH_-F7dmsQ/zh-cn_image_0000002675011413.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9DD8E8BFBEBCF637C03F5D42E3E24A6870EED1FE4FF4BAFFF811DBD60ECBDBE)

开发者也可以直接点击故障分析页面，经过条件筛选后可查看具体的TOP问题列表，点击查看可进入问题详情页进一步分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/1FdW9yiwSWyJfkDRV9mCVw/zh-cn_image_0000002645091462.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2C5B6C04C77D38F213CE23C4A541F2166BA471125335757AF8F50826CE82044)

#### 问题查看与聚类

**聚类规则说明**

平台根据以下规则进行问题聚类：

- 相同特征ID：将具有相同特征ID的问题聚合在一起。
- 相同函数名：同一函数发生的冻屏问题会被聚合在一起。

**TOP问题查看**

进入故障分析界面，筛选冻屏问题范围：

在界面可以设置不同的筛选条件对冻屏问题进行个性化分析。筛选条件设置完成后点击“查询”，即可查看指定时间范围和条件下的三类指标数据的变化趋势，包括冻屏率、冻屏次数、冻屏设备数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/pWKrZbC9Sb6MPzGyRElCuw/zh-cn_image_0000002644931548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=590B6AEE6AE7A5AF133FFE599B780671A0A99116389B7F8DF1FFBF9ED08D1FFE)

**TOP根因聚类**

完成筛选后，开发者可进一步查看TOP问题列表，在问题列表中，每个问题都是同一类问题的汇总。APMS平台会将具有相同特征ID的问题聚合成一条记录，并按照发生次数进行排序，开发者可高优处理TOP问题。点击“查看”进入问题详情页，进一步查看问题详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/LlOFyq9wQRO9INi7nLDDzw/zh-cn_image_0000002675091259.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=D959D4E7505385C55A0A0B2EA6E83D27CC5E9DD27BD16F0CB7EC95A9B32F22AB)

开发者也可以查看TOP耗时函数，APMS会根据函数名，将相同函数发生的问题聚类成一个记录，并按照故障出现次数进行排序，开发者可根据函数名排查自己的业务逻辑。点击“查看”进入问题详情页，进一步查看问题详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/S8gDGkkHTe-rww_cmzG4Tg/zh-cn_image_0000002675011415.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EC57724121720C87F45C0223FC5B43A2255E3373CF80A1B6A1821F4F05736C8)

#### 根因定位与分析

**基础定位信息**

点击应用冻屏信息详情列表某个问题进入详情页后，APMS将提供以下核心分析信息，帮助开发者定位根因。

- 问题概要：展示问题的核心身份信息，包括问题特征ID、故障原因、故障模块，帮助开发者快速判断冻屏的基本属性。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/Q9tygMEzSL21MbcsWjexFQ/zh-cn_image_0000002645091464.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=849ABA617F6E67A22680329BE3DD1A216690CF1E0878FAC55C917A0D15970045)
- 聚类数据：基于堆栈关键行和过滤条件，筛选同类故障并进行聚类，从而帮助开发者评估问题的影响范围与严重程度。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/zRZmn62QSzeLlymE8AvbAg/zh-cn_image_0000002644931550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7FC6B8BFCE83C6DE2F89C251FF0D7C1B87E0E905ACB563F1A1DC0BD242B0FD5)
- 分析报告：提供问题发生时的完整上下文，包括环境信息（设备型号、系统版本、ROM 版本、前后台状态等）、堆栈信息、日志文件，并基于分析结果给出修复建议，辅助开发者高效完成问题排查与闭环。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/BFF-dvYPTEOOTy5LmItsoQ/zh-cn_image_0000002675091261.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=77DF6690EFF66B397C23D7EFE8A594F95ACD3CBC5F880039F837D238CE7E00AB)
- 故障详情：可根据平台解析出的故障原因，参照修复建议定位代码问题，完成问题修复与验证。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/pzITghhvSauOJGOZIKEaOA/zh-cn_image_0000002675011417.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=784ED319873399E1CA362FD0DBC27A2FBBFE711EC39000F661C35A82966F5742)
- 证据链：证据链会展示问题发生的堆栈并标出故障处，同时会说明问题根因的判断依据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/4R0tdih2S5yJQhJSghUoqA/zh-cn_image_0000002645091466.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=D62D3C0B81F7190037EA9C57AEF4962881D1663E2CB9D5E71A8BCA1CA9068729)
- 现场数据：现场数据为开发者提供冻屏时刻的完整运行上下文（包含堆栈信息、页面导航轨迹、CPU信息、内存信息与热档位等），便于精准还原用户操作路径与触发场景。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/InyBsV3xSEOZY5OSIuKZcg/zh-cn_image_0000002644931552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE5A5E6C1E782BEB78FFB44DCA4BCBCB10F069B8B95EADBE36D341AF357D734B)
- 采样栈还原堆栈：通过上传SourceMap或.so符号表文件，可将混淆后的堆栈地址还原为可读的代码行号与函数名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/SYwXsiWTSC-0MNP14IqzUQ/zh-cn_image_0000002675091263.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC152988E51320620794B4F659723B7EA2D6B9F9CA56ACD1EDAA666075617A5F)

**下钻分析**

下钻分析的核心逻辑是：从一个汇总的指标或表象问题出发，将其拆分为多个组成部分，然后挑出最关键的线索继续向下拆分。重复这一过程，直至定位到具体的根因。平台会根据聚类id或pathname（函数/so路径名称）进行聚类并筛选TOP应用版本、系统版本以及设备型号。开发者可根据此重点关注问题高发的版本及设备，更精确的定位问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/RDp4f8wyR5WHK78tCXxLXA/zh-cn_image_0000002675011419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F9074CF87F5EFCC924B0077C38CE675FA509C97E10CE200357B35CF98FA4D54)

**AI分析**

平台提供了AI分析日志的功能，会解析问题堆栈，并给出问题根因以及修复建议，协助开发者处理问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/fFxCKFZ1TAiEqmEUX-vegQ/zh-cn_image_0000002645091468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=15A0D25CBE2A9BD87AB3BEC4F75C0B1ECA2B65FC2A4E239DBB7AD38801B1CBD6)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/-Ivr9O1pS1-hWR7ddqi-6A/zh-cn_image_0000002644931554.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D7E94CCA6A84537D1DED41AEE56DDB4A128BF5A8797BA4982A86E17ADBD0C6D)

#### 修复建议与问题闭环

**修复建议**

故障详情页面会给到修复建议，开发者可以通过给出的建议优化代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/QfKqG1iKQ22XrmdvRfk9pw/zh-cn_image_0000002675091265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEA551B066AFAD023C4BB844570F1312DF34182B3E9235474215D6ED9E54B5DC)

**问题闭环**

1. 修改问题之后，可以在分析页面的问题列表中，将对应的问题处标记已修复，并关注新版本的冻屏数据。
2. 对比修复前后的问题发生率，确认修复是否有效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/EcLhiUL6ReKaS1aPtveheQ/zh-cn_image_0000002675011421.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C679F7E6D0AF969EBD5D149F8AAD73E9B73A84D84261EA52B8561550630DF29)

**故障模式库**

故障模式库中会收录常见的应用冻屏事件，针对不同的冻屏事件提供最佳实践和修复方案，并提供案例库，收录冻屏问题案例和解决过程。开发者可以根据故障匹配到对应的案例，更方便高效的优化问题。

#### 基于Operation Analyzer平台分析

Operation Analyzer平台是指DevEco Studio的Operation Analyzer插件。在DevEco Studio上可以通过此插件查看到应用对应的故障数据，数据和APMS平台上一致。

#### Operation Analyzer平台入口

打开DevEco Studio后，在左侧可看到Operation Analyzer图标，点击后选择应用，再点击应用冻屏即可查看该类故障数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/RphDyTVVQd6ju8nCaYZrvw/zh-cn_image_0000002645091470.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC457161ED3C70F6E964DE1F8E74D6B874FBE770F374AC27663FEF5D16A3AE38)

如果左侧没有出现Operation Analyzer平台图标，也可通过上方导航栏的视图窗口进入。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/avVDy5n8S0CBQkVmYuG3Ow/zh-cn_image_0000002644931558.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDB8C46BC3C678A521D5353BCDAC36F90F72D1B08B9F4D3DA11C8509AE49B159)

#### 问题分析

**Operation Analyzer平台问题查看**

开发者可自定义筛选条件来筛选需要查看的问题，可点击功能列表下具体的问题进一步查看问题详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/n6C5uZVWRvicFYKbozaD3w/zh-cn_image_0000002675091269.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=923C545CDECA55C363045058D73C308A6AAF0C8D1AAFFBD4C737E6C0A871D8D6)

开发者也可以点击耗时函数列表，然后点击具体的耗时函数，进一步查看问题详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/lTdfa3kbRt2fvUE9XknQ-w/zh-cn_image_0000002675011423.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AE4DC7F5EA33558F99D02AEF5EA16E120289FA4AE8CD2C385428409A6945662)

**Operation Analyzer平台问题详情**

平台的问题详情页同APMS平台功能相同，开发者可查看故障分析与修复建议排查问题。如果修复建议不能支撑解决问题，可进一步查看证据链、现场数据、采样栈日志进行具体分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/nXYlByRaQjaEupaXDV7OBw/zh-cn_image_0000002645091472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=C146AEA5C6F885254B64337B593C8992D7E53FE9E229A6244376B82BD318A791)

开发者也可以查看问题分布图表，定位问题高发的应用版本、设备型号与系统版本，辅助进一步分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/hD-0_clQRvStIgc6h_AqSg/zh-cn_image_0000002644931560.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8904E081321053A146B36484C68DB831AC9C91FDEEB0E85C9B982559B2B58781)

**Operation Analyzer关联离线符号表**

Operation Analyzer平台提供了堆栈还原的能力，可以通过上传符号表（.so/.map/.json文件）完成堆栈还原，辅助分析问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/FYUgKSSdScm8MbU7dGu8kQ/zh-cn_image_0000002675091271.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADE8FF3BA3BDE6F7048E2EF3ACE94568CE4375BFA28A6BDB3513862A3D10921F)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/ci2T6exfTrKDPPXTgEo0Ug/zh-cn_image_0000002675011425.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=84443C993D1392E30840C15E812DFC04663753C2483BCF9433F10417C7458B62)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/D3efTcigToCO0kBvZ_5jWA/zh-cn_image_0000002645091474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BCAA28354BF82F1BBB1A821189E8738C59F40830EC8AF1B3A8E23FABBD27A89)

**Operation Analyzer关联代码**

堆栈还原后，Operation Analyzer平台可将故障处与项目代码相关联。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/7hafY4RjT2yG1B56rR3D_Q/zh-cn_image_0000002644931562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=238ACE38F26365360FA989055AB10DA0974934F2588F7D59470033D453D9E836)

点击故障处可跳转到源码中对应的代码行，可辅助开发者更高效的定位问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/0WgN6BmpSbS5Pl64e-betw/zh-cn_image_0000002675091273.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D4957D0B3CE7C58FB0FB1741C2B2B8830B8E592C161017C6DBE8A1D05DF041A)

#### 问题修复

Operation Analyzer平台会给出故障分析与修复建议，开发者可根据修复建议修复问题代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/_7_HGnOaROWqxGzEnyAXLw/zh-cn_image_0000002675011427.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5D6A6372F3B4AB43B7308323915245E40FA4AB89B419D68C11E33753E4C1606)
